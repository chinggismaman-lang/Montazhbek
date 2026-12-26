# музыка (118 BPM, синтез) + дыбыс эффектілері + дауыс -> .matin/nesie/mix.wav
import sys,os,wave,subprocess
import numpy as np
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../..");sys.path.insert(0,R+"/sfx");import kit
SR=48000;DUR=57.0;L=int(SR*DUR);B=60/118;TAU=2*np.pi;rng=np.random.default_rng(7)
def buf():return np.zeros((L,2),np.float32)
def put(b,x,t,g=1.,pan=0.):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    n=min(len(x),L-i)
    if n<=0:return
    a=(pan+1)*np.pi/4;b[i:i+n,0]+=x[:n]*g*np.cos(a)*1.41;b[i:i+n,1]+=x[:n]*g*np.sin(a)*1.41
def T(d):return np.arange(int(d*SR))/SR
def filt(x,lo=0,hi=24000,s=.25):
    n=1<<int(np.ceil(np.log2(len(x)+4800)));F=np.fft.rfft(x,n);f=np.fft.rfftfreq(n,1/SR)+1e-6
    m=1/(1+(f/hi)**6)
    if lo:m=m/(1+(lo/f)**6)
    return np.fft.irfft(F*m,n)[:len(x)].astype(np.float32)
def nz(d,lo,hi):x=filt(rng.standard_normal(int(d*SR)),lo,hi);return x/np.max(np.abs(x))
def sweep(f0,f1,d,k,dec):t=T(d);return np.sin(TAU*(f1*t+(f0-f1)/k*(1-np.exp(-k*t))))*np.exp(-t*dec)*np.minimum(1,t*900)
doum=sweep(150,62,.5,28,9)+.12*np.pad(nz(.03,300,3000)*np.linspace(1,0,1440),(0,int(.5*SR)-1440))
tek=nz(.12,900,6000)*np.exp(-T(.12)*55)*.7+np.sin(TAU*410*T(.12))*np.exp(-T(.12)*45)*.5
shk=nz(.09,5000,14000)*np.sin(np.pi*np.linspace(0,1,int(.09*SR)))**2
kick=sweep(190,48,.42,38,8);hat=nz(.05,8000,18000)*np.exp(-T(.05)*90)
clap=sum(np.pad(nz(.16,900,7000)*np.exp(-T(.16)*32),(int(o*SR),int((.03-o)*SR))) for o in(0,.011,.022))/2
def mid(n):return 440*2**((n-69)/12)
def pluck(n,d=.55):
    p=int(SR/mid(n));w=filt(rng.uniform(-1,1,p*4),0,4200)[:p];w=w/np.max(np.abs(w));o=[]
    for _ in range(int(d*SR/p)+1):o.append(w);w=.5*(w+np.roll(w,1))*.988
    x=np.concatenate(o)[:int(d*SR)];return x*np.exp(-T(d)[:len(x)]*4.5)
def bass(n,d,br=6):
    t=T(d);f=mid(n);x=sum(np.sin(TAU*f*k*t)/k*np.exp(-t*(1.2+k*1.3)) for k in range(1,br+1));return np.tanh(x*1.2)*np.minimum(1,t*250)*np.minimum(1,(d-t)*60)
def pad(ns,a,b,at=.6,rel=.6,h=5):
    d=b-a;t=T(d);o=np.zeros((len(t),2),np.float32)
    for n in ns:
        for c in(0,1):
            for dt in(-.12,.1):
                f=mid(n+dt*(1 if c else -.8));ph=rng.uniform(0,TAU)
                o[:,c]+=sum(np.sin(TAU*f*k*t+ph*k)/k**1.7 for k in range(1,h+1))*(1+.18*np.sin(TAU*(.13+.05*c)*t+ph))
    e=np.minimum(1,t/at)*np.minimum(1,(d-t)/rel);o=o*np.clip(e,0,1)[:,None]/len(ns)/2;return o
def addst(b,x,t,g):i=int(t*SR);n=min(len(x),L-i);b[i:i+n]+=x[:n]*g
M=buf();W=buf();P=buf() # құрғақ, жаңғырықты, пульске басылатын
# --- дрон (басы мен соңы бірдей: loop)
addst(W,pad([26,38,45],0,4.2,.25,2.,6),0,.55);addst(W,pad([26,38,45],54.3,57,1.2,.25,6),54.3,.55)
addst(W,pad([38,45,50],3,15.5,1.5,1.5,4),3,.20)
CH=[(38,[62,65,69,74]),(34,[58,62,65,70]),(31,[55,58,62,67]),(33,[57,61,64,69])]
def ch(i):return CH[(i//8)%4] # аккорд 2 такт
nb=int(55/B)
for i in range(nb):
    t=i*B
    if 2.4<t<21.2: # этникалық перкуссия (максум)
        lv=.6 if t<8 else .85
        for e,s in[(0,'D'),(.5,'T')] if i%4==0 else [(.5,'T')] if i%4==1 else [(0,'D')] if i%4==2 else [(0,'T')]:put(M,doum if s=='D' else tek,t+e*B,lv*(.8 if s=='D' else .34),.0 if s=='D' else .25);put(W,tek,t+e*B,.09 if s=='T' else 0)
        if t>8:
            for k in range(4):put(M,shk,t+k*B/4,.13*(1 if k%2==0 else .55),-.35)
        if t>8 and i%8==7:
            for k in range(4):put(M,tek,t+k*B/4,.16+.05*k,.3)
    if 11.1<t<21.2 or 48.4<t<54.2: # пиццикато
        r,c=ch(i);pat=[0,2,1,3]
        for k in range(2):x=pluck(c[pat[(i*2+k)%4]]+(12 if (i*2+k)%8==7 else 0));put(M,x,t+k*B/2,.34,(-.4,.4)[k]);put(W,x,t+k*B/2,.2,(.4,-.4)[k])
    if 15.2<t<21.2:
        r,_=ch(i);
        for k in range(2):put(P,bass(r+(12 if k else 0),B*.46),t+k*B/2,.30 if t<17.5 else .40)
    if 32.4<t<54.3: # цифрлық бөлік
        r,c=ch(i);hot=39.9<t<42.7;gap=42.75<t<43.9
        if not gap:
            put(M,kick,t,.85)
            if i%2:put(M,clap,t,.34);put(W,clap,t,.12)
            for k in range(4):put(M,hat,t+k*B/4,.17*(1 if k==2 else .5),.3*(-1)**k)
            low=0 if t<35.8 else -12
            for k in range(4 if hot else 2):n=4 if hot else 2;put(P,bass(r+(0 if k%2==0 else 12)+(low+12 if low else 0)-(0 if not low else 12),B/n*.9,8),t+k*B/n,.46)
            if t>35.8:put(P,bass(r-12 if r>33 else r,B*.9,2),t,.4)
            if t>32.4 and t<48.4:
                for k in range(4):put(W,pluck(c[(i+k*3)%4]+12,.2),t+k*B/4,.09,.6*(-1)**k)
        if hot:
            g=(t-39.9)/2.9
            for k in range(8 if t>41.6 else 4):n=8 if t>41.6 else 4;put(M,tek,t+k*B/n,.12+.3*g,.2*(-1)**k)
        if t>48.4 and i%4 in(0,2):put(M,doum,t,.45)
        if 44<t<48.4:
            for k in range(4):
                if rng.random()<.45:x=np.sign(np.sin(TAU*rng.uniform(900,4000)*T(.035)))*np.linspace(1,0,1680);put(M,x,t+k*B/4,.045,rng.uniform(-.9,.9))
for i in range(0,nb,8): # аккорд төсеніші
    a,b=i*B,(i+8)*B
    for s,e in((15.2,21.3),(32.5,42.78),(44,54.6)):
        x,y=max(a,s),min(b,e)
        if y-x>.4:addst(P,pad([n for n in ch(i)[1]],x,y,.12,.12,7),x,.24)
# кернеулі нота (риба), сосын ашық аккорд
t=T(6.2);x=pad([26,38,39],21.85,28.05,.5,.5,7);x*=(1+.35*np.sin(TAU*5.9*t))[:len(x),None];addst(W,x,21.85,.62)
addst(W,pad([38,50,57,62,66],27.9,32.5,.9,.5,4),27.9,.55)
for k,n in enumerate([62,66,69,74]):put(W,pluck(n,1.4),31.45+k*.06,.4,-.3+.2*k)
# үзіліс 21,3–21,8
sd=np.ones(L,np.float32)
for i in range(nb):
    t0=i*B
    if 32.4<t0<54.3 and not 42.75<t0<43.9:j=int(t0*SR);n=int(.2*SR);sd[j:j+n]=np.minimum(sd[j:j+n],.35+.65*np.linspace(0,1,n))
P*=sd[:,None]
def verb(x,d=1.5,lo=250,hi=6000):
    n=int(d*SR);o=np.zeros_like(x)
    for c in(0,1):
        ir=filt(rng.standard_normal(n),lo,hi)*np.exp(-np.arange(n)/SR*4.2);ir/=np.sqrt(np.sum(ir**2));m=1<<int(np.ceil(np.log2(L+n)));o[:,c]=np.fft.irfft(np.fft.rfft(x[:,c],m)*np.fft.rfft(ir,m),m)[:L]
    return o
mus=M+P+W+verb(W)*.55
cut=np.ones(L,np.float32);a,b=int(21.3*SR),int(21.8*SR);cut[a:b]=0;cut[a-240:a]=np.linspace(1,0,240);cut[b:b+480]=np.linspace(0,1,480);mus*=cut[:,None]
mus/=np.sqrt(np.mean(mus**2))
# --- эффектілер
S=buf();V=buf()
def sfx(i,t,g=.5,pan=0,w=.0,rev=False,end=None):
    x,s=kit._load(i);x=x/np.max(np.abs(x))
    if rev:x=x[::-1];s=len(x)
    if end:x=x[:int(end*SR)].copy();n=min(len(x),2400);x[-n:]*=np.linspace(1,0,n)
    put(S,x,t-s/SR,g,pan)
    if w:put(V,x,t-s/SR,g*w,pan)
def env(d,a=.3):n=int(d*SR);k=int(n*a);return np.concatenate([np.linspace(0,1,k)**1.5,np.linspace(1,0,n-k)**1.5])
def rustle(t,d,g,pan=0):x=nz(d,2500,11000)*env(d)*(.55+.45*np.abs(filt(rng.standard_normal(int(d*SR)),0,18)*12).clip(0,1));put(S,x,t,g,pan)
def scrape(t,d,g):x=nz(d,60,700)*env(d,.6)*(.6+.4*np.sign(np.sin(TAU*23*T(d))));put(S,x,t,g);put(V,x,t,g*.4)
sfx('money-coin-spin',1.05,.34,rev=False);sfx('reverse-whoosh-short-soft',.42,.25);sfx('bass-sub-drop-short',.42,.6);sfx('shimmer-short-soft',1.1,.2);rustle(.95,1.3,.3,-.2);rustle(1.5,.8,.2,.3)
sfx('props-splash',2.4,.22);sfx('impact-heavy-soft',3.28,.55);sfx('impact-light-soft',3.62,.3);rustle(3.3,.6,.12);sfx('foley-wood-touch',4.18,.35,-.3);sfx('money-coin-stack',4.72,.22,.3);sfx('writing-pencil-write',5.35,.3);sfx('writing-pencil-write',6.35,.28,end=1.0);sfx('impact-heavy-firm',7.38,.45)
scrape(7.75,1.0,.5);sfx('impact-deep-firm',8.66,.6,w=.5);sfx('foley-wood-touch',8.72,.3,w=.6);sfx('click-snap-firm',10.06,.42,-.4,.5);sfx('click-snap-firm',10.5,.42,.4,.5)
sfx('whoosh-slow-soft',11.5,.35,-.3);sfx('shimmer-medium-sparkle',12.0,.2,.3);sfx('tone-ding-high',12.8,.24,0,.6);sfx('impact-deep-soft',12.8,.4);sfx('foley-card-slide',13.0,.3)
sfx('foley-wood-slide',15.1,.4);sfx('money-coin-stack',15.6,.2,-.4);sfx('money-coin-stack',15.95,.18,.4);sfx('riser-1s-soft',17.6,.3);sfx('foley-glass-touch',17.66,.4,0,.6);sfx('impact-deep-firm',17.68,.5)
sfx('reverse-whoosh-medium-strong',18.78,.45);sfx('pop-medium-in',18.95,.3);sfx('digital-blip-subtle',20.16,.25);sfx('whoosh-fast-soft',20.44,.3);sfx('click-button-firm',20.97,.7);sfx('notification-success-clear',21.05,.3,0,.4,end=.28)
sfx('zip-out-hard',21.82,.45,0,.4);sfx('move-spring',21.95,.2);sfx('mechanical-ratchet-heavy',22.5,.2,-.3);sfx('boom-hit-strong',24.3,.75,0,.3);sfx('impact-deep-hard',25.94,.55);sfx('cinematic-slam-big',26.9,.55)
for k in range(4):sfx('props-page-turn',27.95+k*.3,.32,.3*(-1)**k)
sfx('writing-marker-draw',30.12,.42,.3,end=.5);sfx('whoosh-medium-soft',30.75,.25,.5);sfx('tone-ding-mid',31.5,.3,0,.7);[sfx('foley-paper-touch',30.95+k*.16,.28,(-.4,0,.4)[k]) for k in range(3)]
sfx('foley-paper-slide',32.35,.35);sfx('whoosh-slow-medium',33.2,.3,.6)
for k in range(8):sfx('data-tick',32.75+k*.25,.3,.7-.15*k)
sfx('reverse-whoosh-medium-strong',34.66,.4);sfx('impact-deep-hard',34.68,.65)
sfx('transform-grow',36.4,.3);sfx('data-countup-long',36.55,.26);sfx('riser-2s-soft',38.62,.3);sfx('cinematic-metal-big',38.64,.55);sfx('boom-hit-medium',38.64,.5)
sfx('whoosh-fast-medium',39.95,.35);sfx('riser-2s-strong',42.72,.5);sfx('digital-breach',42.78,.26);sfx('cinematic-slam-massive',42.78,.4);sfx('bass-sub-drop-medium',42.8,.36);sfx('foley-glass-touch',42.84,.4,.5,.6);sfx('foley-glass-touch',42.97,.3,-.5,.6)
for k in range(6):sfx('mechanical-latch-light',44.1+k*.09,.28,.8-.32*k)
sfx('impact-heavy-firm',44.62,.4);sfx('transform-stretch',46.46,.32,-.9);sfx('transform-stretch',46.47,.32,.9);sfx('whoosh-medium-medium',46.95,.35);sfx('impact-deep-firm',46.98,.5)
sfx('whoosh-slow-medium',48.5,.35);sfx('digital-process-subtle',48.8,.25);rustle(49.6,.9,.26,-.3);sfx('money-coin-drop',50.4,.26,.3);sfx('tone-ding-low',51.22,.25,0,.5);sfx('riser-2s-soft',54.4,.32);sfx('mechanical-lock-heavy',54.3,.3)
sfx('boom-hit-strong',54.5,.7,0,.4);sfx('shimmer-long-soft',54.55,.22,0,.5);sfx('foley-glass-touch',54.52,.25,0,.8);sfx('reverse-whoosh-medium-soft',56.4,.2);sfx('money-coin-drop',56.35,.15,0,.5)
fx=S+verb(V,1.8)*.9
# --- дауыс
raw=subprocess.run(['ffmpeg','-v','error','-i',R+'/Бастапқы/nesie-dauys.mp3','-af','highpass=f=75,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout
v=np.zeros(L,np.float32);r=np.frombuffer(raw,np.float32);v[:min(L,len(r))]=r[:L]
act=np.abs(v)>.02;v*=.14/np.sqrt(np.mean(v[act]**2))
n=int(.12*SR);e=np.convolve(np.abs(v),np.ones(n)/n,'same');d=np.clip(e/.05,0,1)
k=int(.18*SR);c=np.cumsum(np.pad(d,(k,k),'edge'));d=((c[2*k:]-c[:-2*k])/(2*k))[:L]
D=1-.45*d
D*=np.interp(np.arange(L)/SR,[0,20,22,32,33,57],[1.45,1.45,1.25,1.25,1,1])
mix=mus*(.062*D)[:,None]+fx*(.62*(1-.3*d))[:,None]+v[:,None]
f=int(.03*SR);mix[-f:]*=np.linspace(1,.0,f)[:,None]
mix=np.tanh(mix*1.1)
def save(n,x):
    with wave.open(R+'/.matin/nesie/'+n,'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
save('mix.wav',mix)
db=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
print("сек  дауыс музыка эффект")
for s in range(0,57,3):q=slice(s*SR,(s+3)*SR);print(s,*(round(float(db(y[q])),1) for y in(v,mus*(.062*D)[:,None],fx*(.62*(1-.3*d))[:,None])))
