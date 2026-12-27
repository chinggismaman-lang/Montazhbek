# ортақ микшер: дауыс + music/ әуендері + SFX Kit. Әр бөлімнің ep<N>_sound.py файлы осыны қолданады.
import numpy as np,subprocess,glob,os,json,re
SR=44100;R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../..");rng=np.random.default_rng(7)
def load(p,af="anull"): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-af",af,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.float32).astype(float)
def _l(p):
    j=json.load(open(f"{R}/{p}"));return j if isinstance(j,list) else j.get("sounds") or j.get("tracks")
KIT={x["id"]:x for x in _l("sfx/sounds.json")};TR={x["id"]:x for x in _l("music/music.json")}
F={os.path.basename(p)[:-4]:p for p in glob.glob(f"{R}/sfx/sounds/*/*.wav")}
def box(x,w):
    c=np.cumsum(np.concatenate([np.zeros(w//2+1),x,np.zeros(w-w//2)]));return (c[w:]-c[:-w])[:len(x)]/w
class Mix:
    def __init__(s,dur,voice):
        s.D=dur;s.N=int(dur*SR);s.mus=np.zeros(s.N+SR*8);s.fx=np.zeros(s.N+SR*8);s.c={};s.used=[]
        v=load(f"{R}/{voice}","dynaudnorm=f=500:g=9:m=4:p=0.6:r=0.12");s.V=np.zeros(len(s.mus));s.V[:len(v)]=v
    def put(s,b,x,t,v=1.):
        i=int(t*SR)
        if i<0:x=x[-i:];i=0
        n=min(len(x),len(b)-i);b[i:i+n]+=x[:n]*v
    def S(s,id,t,v=.6,cut=None):
        if id not in s.c:
            x=load(F[id]);s.c[id]=x/np.abs(x).max()
        x=s.c[id]
        if cut:x=x[:int(cut*SR)].copy();x[-2000:]*=np.linspace(1,0,2000)
        s.put(s.fx,x,t-KIT[id]["sync"]["at"],v)
    def M(s,id,a,b,off=0,db=0,fi=.4,fo=.6):
        """әуен: a..b секунд, off — әуеннің ішіндегі басы, fo=0.04 — кілт үзілу"""
        x=load(f"{R}/{TR[id]['file']}");x=x[int(off*SR):int((off+b-a)*SR)].copy()
        n=int(fi*SR);x[:n]*=np.linspace(0,1,n);n=int(fo*SR);x[-n:]*=np.linspace(1,0,n);s.put(s.mus,x,a,10**(db/20))
        if id not in s.used:s.used.append(id)
    def heart(s,t,v=.5):
        q=np.arange(int(.35*SR))/SR
        for d,a in((0,1),(.24,.7)):s.put(s.fx,np.sin(2*np.pi*(52*q+2*(1-np.exp(-q*30))))*np.exp(-q*13)*np.clip(q/.006,0,1),t+d,v*a)
    def drone(s,a,b,f=55,v=.16):
        t=np.arange(int((b-a)*SR))/SR;x=sum(np.sin(2*np.pi*f*h*d*t+h)/h**1.5 for h in range(1,6) for d in(.997,1.003))*.3
        s.put(s.fx,x*np.clip(t/1.2,0,1)*np.clip((b-a-t)/1.2,0,1),a,v)
    def sizzle(s,a,d,v=.17):
        n=int(d*SR);z=np.diff(rng.normal(size=n),2,prepend=[0,0]);tt=np.arange(n)/SR;cr=np.convolve((rng.random(n)>.9985)*rng.random(n),np.exp(-np.arange(300)/60),"same")
        z=z/np.abs(z).max()*(.5+.5*np.abs(np.sin(tt*np.pi/.46)))+cr*rng.normal(size=n)*.6;s.put(s.fx,z*np.clip(tt/.1,0,1)*np.clip((d-tt)/.3,0,1),a,v)
    def sigh(s,t,v=.16,d=.9):
        n=int(d*SR);x=np.convolve(rng.normal(size=n),np.ones(14)/14,"same");x-=np.convolve(x,np.ones(90)/90,"same");tt=np.arange(n)/SR;s.put(s.fx,x/np.abs(x).max()*np.sin(np.pi*np.clip(tt/d,0,1))**1.5,t,v)
    def out(s,path,music_db=-14,fx=.85):
        N=s.N;V=s.V;e=np.sqrt(np.maximum(box(V**2,int(.12*SR)),0));e=box(np.clip(e/.06,0,1),int(.3*SR));mus=(s.mus*10**(music_db/20)*(1-.5*e))[:N];V=V[:N];f=s.fx[:N]*fx
        db=lambda x,i:round(20*np.log10(np.sqrt((x[int(i*SR):int((i+4)*SR)]**2).mean())+1e-6))
        for i in range(0,int(s.D)-3,4):print(f"{i}: д{db(V,i)} м{db(mus,i)} э{db(f,i)}",end=" | ")
        m=V+mus+f;k=int(.8*SR);m[-k:]*=np.linspace(1,0,k)
        p=subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","volume=4.3dB,aresample=192000,alimiter=limit=0.82:attack=3:release=80:level=0,aresample=48000",path],input=np.stack([m,m],1).astype(np.float32).tobytes(),check=True)
        print("\nMusic: "+"; ".join(f"{TR[i]['title']} – {TR[i]['artist']}" for i in s.used))
