# дауыс + өзіміз құрған музыка + SFX Kit -> .matin/uishik/mix.wav
import numpy as np,subprocess,glob,os,json
SR=44100;D=86.7;N=int(D*SR);R="../..";rng=np.random.default_rng(7)
def load(p,af="anull"): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-af",af,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.float32).astype(float)
KIT={x["id"]:x for x in (lambda j:j if isinstance(j,list) else j["sounds"])(json.load(open(f"{R}/sfx/sounds.json")))}
F={os.path.basename(p)[:-4]:p for p in glob.glob(f"{R}/sfx/sounds/*/*.wav")}
mus=np.zeros(N+SR*6);fx=np.zeros(N+SR*6)
def box(x,w):
    c=np.cumsum(np.concatenate([np.zeros(w//2+1),x,np.zeros(w-w//2)]));return (c[w:]-c[:-w])[:len(x)]/w
def put(b,x,t,v=1.):
    i=int(t*SR);
    if i<0:x=x[-i:];i=0
    n=min(len(x),len(b)-i);b[i:i+n]+=x[:n]*v
def sync(id):
    for k,v in KIT[id].items():
        if "sync" in k and isinstance(v,(int,float)): return v/1000 if k.endswith("ms") else v
        if "sync" in k and isinstance(v,dict):
            for a,b in v.items():
                if isinstance(b,(int,float)): return b/1000 if a.endswith("ms") else b
    return 0
def S(id,t,v=.6,cut=None):
    x=load(F[id]);x=x/np.abs(x).max()
    if cut: x=x[:int(cut*SR)].copy();x[-2000:]*=np.linspace(1,0,2000)
    put(fx,x,t-sync(id),v)
hz=lambda m:440*2**((m-69)/12)
def note(m,dur,kind):
    f=hz(m)
    if kind=="str":
        n=int((dur+.5)*SR);t=np.arange(n)/SR;x=sum(np.sin(2*np.pi*f*d*h*t+h+.35*np.sin(2*np.pi*5*t)*h*.3)/h**1.7 for h in range(1,7) for d in(.997,1.003));return x*np.clip(t/.35,0,1)*np.clip((dur+.5-t)/.5,0,1)*.25
    p={"pizz":(.5,[1,.55,.3,.16,.08],9,1),"cel":(1.6,[1,0,0,.35,0,0,.06],3.2,1),"mar":(.7,[1,0,0,.4,0,0,0,0,.08],8,1),"pno":(2.6,[1,.5,.32,.2,.12,.07,.04],1.5,1.0004)}[kind]
    t=np.arange(int(p[0]*SR))/SR;x=sum(a*np.sin(2*np.pi*f*(h+1)*p[3]**(h*h)*t)*np.exp(-p[2]*(1+h*.35)*t) for h,a in enumerate(p[1]) if a);x*=np.clip(t/.004,0,1)
    x[-2000:]*=np.linspace(1,0,2000);return x*.5
def M(t,m,v,kind,dur=1): put(mus,note(m,dur,kind),t+rng.uniform(-.006,.006),v*rng.uniform(.88,1.05))
def seq(a,b,step,f):
    i=0
    while a+i*step<b-.02: f(a+i*step,i);i+=1
# 1: түнгі жұмсақ -> жеңіл таңғы -> кілт үзіледі
seq(.1,3.3,.2,lambda t,i:M(t,[60,67,72,76,74,72,67,64][i%8],.28,"pno"))
C=[[60,64,67],[57,60,64],[65,69,72],[67,71,74]]
def light(t,i):
    c=C[i//8%4]
    if i%4==0:M(t,c[0]-12,.42,"pizz")
    if i%4==2:M(t,c[1],.24,"pizz");M(t,c[2],.24,"pizz")
    p=[2,None,1,2,None,0,1,None][i%8]
    if p is not None:M(t,c[p]+12,.34,"mar")
seq(3.36,11.4,.235,light)
# 2: ширыққан пиццикато
Q=[[50,53,57],[50,53,58],[46,50,53],[45,49,52]]
def tense(t,i):
    c=Q[i//8%4];M(t,c[[0,1,2,1,0,2,1,2][i%8]]+(12 if i%4==3 else 0),.42 if i%4==0 else .27,"pizz")
    if i%8==0:M(t,c[0]-12,.5,"pizz")
seq(17.2,28.0,.205,tense)
M(15.6,38,.3,"str",1.4)
# 3: жұмбақ
G=[[57,64,69,72],[57,63,69,72],[53,60,68,72],[52,59,64,68]]
def myst(t,i):
    c=G[i//8%4];q=[0,None,2,3,None,1,3,None][i%8]
    if q is not None:M(t,c[q]+12,.27,"cel")
    if i%8==0:M(t,c[0]-12,.4,"pizz")
seq(28.15,41.4,.32,myst)
# 4: алаңдаулы ішектілер
for i,c in enumerate([[50,57,62,65],[46,53,58,65],[43,55,58,62],[45,52,57,61]]):
    for m in c:M(41.7+i*3.35,m,.13,"str",3.35)
seq(45,55.1,.42,lambda t,i:M(t,[38,38,41,38][i%4],.3,"pizz"))
# 5: мұңлы пианино -> кернеу
for i,(b,ms) in enumerate([(45,[69,72,76,72]),(41,[69,72,77,72]),(48,[67,72,76,79]),(43,[67,71,74,71]),(45,[69,72,76,81]),(41,[69,72,77,76])]):
    t=55.5+i*1.85
    M(t,b,.42,"pno");M(t,b+7,.2,"pno")
    for j,m in enumerate(ms):M(t+j*.46,m,.3,"pno")
def glue(t,i):M(t,[45,45,52,45,53,45,52,51][i%8],.3+.02*i*.5,"pizz");M(t,[69,68][i//4%2],.05+.0025*i,"str",.18)
seq(66.7,71.25,.155,glue)
for m in(45,51,57):M(67.4,m,.1,"str",3.8)
# 6: үнсіздік + терең дрон; соңы
M(74.2,33,.2,"str",8.2);M(74.2,40,.09,"str",8.2)
for t,m in((83.0,69),(83.75,72),(84.9,76),(85.25,71)):M(t,m,.32,"cel")
# музыка: дауыс кезінде басылады; кілт үзілістер
v=load(f"{R}/Бастапқы/uishik_dauys.mp3","dynaudnorm=f=500:g=9:m=4:p=0.6:r=0.12");V=np.zeros(len(mus));V[:len(v)]=v
def gate(t,f=.04):
    i=int(t*SR);return i,int(f*SR)
for a,b in((11.42,15.58),(28.06,28.12),(41.5,41.65),(71.42,74.1)):
    i,f=gate(a);j=int(b*SR);mus[i:i+f]*=np.linspace(1,0,f);mus[i+f:j]=0
w=int(.12*SR);e=np.sqrt(np.maximum(box(V**2,w),0));e=np.clip(e/.09,0,1);w=int(.25*SR);e=box(e,w)
wet=np.zeros_like(mus)
for d,g in((.031,.28),(.053,.22),(.089,.17),(.137,.12),(.211,.08)):k=int(d*SR);wet[k:]+=mus[:-k]*g
mus=(mus+wet)*(1-.42*e)
# --- эффектілер
sn=lambda d:np.arange(int(d*SR))/SR
for i in range(7):S("pop-small-in",.25+i*.28,.2)
for t in(3.35,5.15,7.35,14.2,17.65,28.05,30.85,57.1,62.55,79.65):S("whoosh-fast-medium",t,.24)
for t in(19.85,26.3,35.2,41.55,47.8,74.1):S("whoosh-medium-soft",t,.25)
S("impact-medium-firm",4.13,.6);S("impact-light-firm",5.95,.55);S("shimmer-medium-soft",6.05,.28)
t=sn(1.3)
for i in range(9):S("impact-light-soft",7.5+i*.165,.32)          # жүгірген аяқ
S("props-tape",10.75,.35);S("props-tape",11.12,.5,.32);S("impact-medium-hard",11.42,.5) # киіз «сырт»
S("bass-sub-drop-medium",12.0,.55);S("impact-heavy-firm",12.76,.7);S("boom-drop-soft",12.78,.45)
for t0,s in((14.72,"impact-medium-soft"),(14.86,"impact-medium-firm"),(14.95,"impact-heavy-firm"),(15.08,"impact-light-firm"),(15.2,"impact-medium-soft"),(15.36,"impact-light-firm")):S(s,t0,.5)
S("foley-wood-slide",16.6,.5);S("foley-wood-touch",17.2,.4)
S("impact-deep-firm",22.3,.5);S("props-book-close",24.38,1.);S("impact-medium-hard",24.38,.45)
S("impact-light-soft",32.15,.4)
S("impact-light-soft",38.1,.6);S("shimmer-medium-soft",38.25,.35);S("move-spring",40.25,.13)
S("time-clock",42.0,.22);S("time-clock",45.0,.2)
S("cinematic-drum-big",53.12,.6);S("bass-rumble-medium",53.9,.35)
for k in range(4):S("time-clock",55.4+k*3,.28 if k else .4)
for i in range(6):S("impact-light-soft",57.3+i*.24,.26)
for i in range(4):S("impact-light-soft",63.45+i*.42,.3)
S("mechanical-switch-light",66.7,.35)
# желім шыжылы
n=int(2.4*SR);z=rng.normal(size=n);z=np.diff(z,prepend=0);z=np.diff(z,prepend=0);cr=np.convolve((rng.random(n)>.9985)*rng.random(n),np.exp(-np.arange(300)/60),"same")
tt=np.arange(n)/SR;z=z/np.abs(z).max()*(.5+.5*np.abs(np.sin(tt*np.pi/.46)))+cr*rng.normal(size=n)*.6;z*=np.clip(tt/.1,0,1)*np.clip((2.4-tt)/.3,0,1);put(fx,z,67.4,.17)
# терең күрсініс (Мәдина)
n=int(.9*SR);s=rng.normal(size=n);s=np.convolve(s,np.ones(14)/14,"same");s-=np.convolve(s,np.ones(90)/90,"same");tt=np.arange(n)/SR;s=s/np.abs(s).max()*np.sin(np.pi*np.clip(tt/.9,0,1))**1.5;put(fx,s,43.4,.16)
S("cinematic-metal-big",71.42,.4,1.);S("mechanical-lock-heavy",71.42,.8);S("impact-heavy-hard",71.42,.5);S("foley-wood-touch",73.3,.7);S("impact-medium-firm",73.3,.4)
def heart(t,v):
    q=np.arange(int(.35*SR))/SR
    for d,a in((0,1),(.24,.7)):put(fx,np.sin(2*np.pi*(52*q+6*(1-np.exp(-q*30))/30*10))*np.exp(-q*13)*np.clip(q/.006,0,1),t+d,v*a)
for i in range(9):heart(74.42+i*.87,.55 if i<4 else .4)
for i in range(3):S("impact-light-firm",78.3+i*.17,.35)
S("boom-drop-medium",83.0,.7);S("impact-deep-soft",83.75,.55)
mus=mus[:N];fx=fx[:N];V=V[:N];rms=lambda x:np.sqrt((x[np.abs(x)>1e-3]**2).mean())
mus*=.20*rms(V)/rms(mus)*1.45
fx*=.85
mx=V+mus+fx;mx[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
print("дауыс",20*np.log10(rms(V)),"музыка",20*np.log10(rms(mus)),"fx пик",np.abs(fx).max(),"пик",np.abs(mx).max())
if os.environ.get("STEMS"):
    db=lambda x,i:round(20*np.log10(rms2(x[int(i*SR):int((i+3)*SR)])+1e-6))
    rms2=lambda x:np.sqrt((x**2).mean())
    for i in range(0,85,3):print(i,"дауыс",db(V,i),"музыка",db(mus,i),"fx",db(fx,i))
np.stack([mx,mx],1).astype(np.float32).tofile("/tmp/claude-0/s/160644119322/scratchpad/m.raw")
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","/tmp/claude-0/s/160644119322/scratchpad/m.raw","-af","volume=4.3dB,aresample=192000,alimiter=limit=0.82:attack=3:release=80:level=0,aresample=48000",f"{R}/.matin/uishik/mix.wav"],check=True)
