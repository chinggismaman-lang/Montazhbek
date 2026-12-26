"""Фондық музыка синтезі + SFX + дауыс араластыру. Қолдануы: p<N>_sound.py ішінен."""
import numpy as np,sys,os,subprocess
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../sfx'); import kit
SR=48000; rng=np.random.default_rng(7)
def nf(m): return 440*2**((m-69)/12)
def T(d): return np.arange(int(d*SR))/SR
def lp(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/np.sqrt(1+(f/fc)**6),len(x))
def hp(x,fc): return x-lp(x,fc)
def fade(x,a=.05,b=.1):
    x=x.copy(); a=max(1,int(a*SR)); b=max(1,int(b*SR)); x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b); return x
def pad(ns,d,fc=900,a=.4,b=.4):
    t=T(d); x=sum(np.sin(2*np.pi*nf(n)*k*(1+dt)*t+p)/k for n in ns for k in (1,2,3,4) for dt,p in ((-.003,0),(.003,1.3))); return fade(lp(x/len(ns)/3,fc),a,b)
def pizz(n,d=.4): t=T(d); return sum(np.sin(2*np.pi*nf(n)*k*t)*np.exp(-t*(9+5*k))/k for k in range(1,6))*fade(np.ones(len(t)),.002,.05)*.6
def bass(n,d=.3): t=T(d); return fade(lp(np.sign(np.sin(2*np.pi*nf(n)*t))*.5+np.sin(2*np.pi*nf(n)*t),380)*np.exp(-t*5),.004,.04)
def taiko(v=1): t=T(.6); return v*(np.sin(2*np.pi*(62*t+38*(1-np.exp(-t*24))/24*2))*np.exp(-t*7)+lp(rng.normal(size=len(t)),900)*np.exp(-t*45)*.8)
def hat(v=1): t=T(.07); return v*hp(rng.normal(size=len(t)),6000)*np.exp(-t*70)*.35
def snare(v=1): t=T(.22); return v*(hp(rng.normal(size=len(t)),1500)*np.exp(-t*22)*.4+np.sin(2*np.pi*190*t)*np.exp(-t*25)*.5)
def trem(n,d,r0=9,r1=16):
    t=T(d); r=r0+(r1-r0)*t/d; x=sum(np.sin(2*np.pi*nf(m)*k*t)/k for m in n for k in range(1,8)); return lp(x,2600)/len(n)*(.55+.45*np.sin(2*np.pi*np.cumsum(r)/SR))*(t/d)**1.3*.4
class Mix:
    def __init__(s,dur): s.n=int(dur*SR); s.m=np.zeros(s.n); s.x=np.zeros(s.n)
    def put(s,b,x,t,v=1):
        i=int(t*SR); 
        if i<0: x=x[-i:]; i=0
        k=min(len(x),s.n-i)
        if k>0: b[i:i+k]+=x[:k]*v
    def bg(s,x,t,v=1): s.put(s.m,x,t,v)
    def fx(s,name,t,v=.5,rate=1,cut=None):
        x,sy=kit._load(name); x=x/np.abs(x).max()
        if rate!=1: x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x); sy=int(sy/rate)
        if cut: x=fade(x[:int(cut*SR)],.001,.06)
        s.put(s.x,x,t-sy/SR,v)
    def mute(s,a,b,f=.03):  # музыканы толық өшіру
        g=np.ones(s.n); i,j,k=int(a*SR),int(b*SR),int(f*SR); g[i:j]=0; g[max(0,i-k):i]=np.linspace(1,0,i-max(0,i-k)); g[j:j+k]=np.linspace(0,1,len(g[j:j+k])); s.m*=g
    def save(s,voice,out,mus=.062,sfx=.36):
        raw=subprocess.run(['ffmpeg','-v','error','-i',voice,'-ac','1','-ar',str(SR),'-af','highpass=f=70','-f','f32le','-'],capture_output=True,check=True).stdout
        v=np.zeros(s.n); q=np.frombuffer(raw,np.float32)[:s.n]; v[:len(q)]=q; v/=np.abs(v).max()
        w=int(.12*SR); e=np.convolve(np.abs(v),np.ones(w)/w,'same'); e=np.convolve(np.clip(e/.06,0,1),np.ones(w)/w,'same')
        m=s.m*mus*(1-.42*e); f=s.x*sfx*(1-.3*e); y=np.tanh((v*.85+m+f)*1.05)
        for nm,z in(('дауыс',v*.85),('музыка',m),('sfx',f)): print(nm,'rms %.1f dB'%(20*np.log10(np.sqrt((z**2).mean())+1e-9)))
        p=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','-ac','2',out],input=y.astype(np.float32).tobytes(),check=True)
# ---- дайын музыкалық бөліктер
def drone(M,a,b,n=33,v=1.,fc=420): M.bg(pad([n,n+1,n+12],b-a,fc,.3,.15),a,v)
def pz(M,a,b,v=.8,st=.25,pat=(57,64,60,64,56,62,59,62)):
    i=0;t=a
    while t<b-.05: M.bg(pizz(pat[i%8]+(12 if i%16>11 else 0)),t,v); (i%4==0) and M.bg(bass(pat[i%8]-24),t,v*.8); t+=st; i+=1
def spy(M,a,b,v=1.,st=.27):
    i=0;t=a
    while t<b-.05: M.bg(bass([33,33,36,33,39,38,36,33][i%8]),t,1.1*v); M.bg(hat(.6 if i%2 else .3),t,v); t+=st; i+=1
def action(M,a,b,bpm=140,v=1.,r=0,lead=False):
    i=0;t=a;e=30/bpm
    while t<b-.05:
        k=i%8
        if k in(0,3,6): M.bg(taiko(1),t,1.2*v)
        if k==4: M.bg(snare(1),t,1.1*v)
        M.bg(hat(.8),t,v); M.bg(bass([28,28,31,28,33,31,28,26][k]+r),t,v)
        if lead: x=trem([[64,71],[67,74],[69,76],[67,71]][(i//8)%4],e*.9,1,1)*0+fade(lp(np.sign(np.sin(2*np.pi*nf([64,67,71,76,74,71,67,69][k]+[0,3,5,2][(i//8)%4])*T(e*.9))),2400),.004,.04); M.bg(x,t,.35*v)
        t+=e; i+=1
    M.bg(pad([40+r,47+r,52+r,55+r],b-a,1800,.05,.1),a,.6*v)
def clock(M,a,b,st=.5,v=.35):
    t=a;i=0
    while t<b-.05: M.fx('click-tap-firm',t,v,1 if i%2 else 1.25); t+=st; i+=1
def heart(M,a,b,st=.85,v=1.4):
    t=a
    while t<b-.05: M.bg(taiko(.9),t,v); M.bg(taiko(.5),t+.2,v); t+=st
def lounge(M,a,b,v=1.):
    ch=[[57,60,64,67],[53,57,60,64],[60,64,67,71],[55,59,62,65]];i=0;t=a;e=60/116/2
    while t<b-.05:
        k=i%8; C=ch[(i//8)%4]
        if k%4==0: M.bg(taiko(.5),t,.8*v)
        if k%2: M.bg(hat(.6),t,v)
        if k in(0,3,6): M.bg(bass(C[0]-24),t,.9*v); [M.bg(pizz(n+0,.6),t,.4*v) for n in C]
        t+=e;i+=1
def piano(n,d=2.2): t=T(d); return sum(np.sin(2*np.pi*nf(n)*k*(1+.0004*k*k)*t)*np.exp(-t*(1.6+.9*k))/k**1.3 for k in range(1,7))*fade(np.ones(len(t)),.003,.2)*.6
def cathar(M,a,b,v=1.):
    ch=[[48,60,64,67,72],[43,59,62,67,71],[45,60,64,69,72],[41,57,60,65,69]];t=a;i=0
    while t<b-.05:
        C=ch[(i//8)%4]; M.bg(piano(C[[1,2,3,4,3,2,3,2][i%8]]),t,v)
        if i%8==0: M.bg(piano(C[0]),t,v); M.bg(pad([C[0],C[1],C[2]],min(2.9,b-t),1300,.5,.5),t,.9*v)
        t+=.36;i+=1
def western(M,a,b,v=1.):
    t=a;i=0
    while t<b-.05:
        x=T(1.1); n=[69,76,74,69,72,71][i%6]; M.bg(fade(np.sin(2*np.pi*(nf(n)*x+3*np.sin(2*np.pi*5.5*x)/5.5)),.06,.3)*.5,t,v); M.bg(pizz(45,1.),t,v); M.bg(pizz(52,.9),t+.3,.7*v); t+=.95;i+=1
