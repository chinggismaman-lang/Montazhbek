"""Маримба музыкасы + эффектілер + дауыс -> mix.wav"""
import sys,numpy as np
from scipy.signal import butter,sosfilt,sosfiltfilt
from scipy.io import wavfile
sys.path.insert(0,'sfx'); import kit
W=sys.argv[1]; SR=48000; sr,v=wavfile.read(W+'/voice.wav'); v=v.astype(np.float32)/32768; N=len(v); DUR=N/SR
mus=np.zeros((N,2),np.float32); fx2=np.zeros((N,2),np.float32); R=np.random.default_rng(5)
f=lambda m:440*2**((m-69)/12); T=lambda d:np.arange(int(d*SR))/SR
def filt(x,c,k='low',o=2): return sosfilt(butter(o,c,k,fs=SR,output='sos'),x)
def put(x,t,g=1,pan=0,buf=mus):
    i=int(t*SR); x=x[:max(0,N-i)]; buf[i:i+len(x),0]+=x*g*min(1,1-pan); buf[i:i+len(x),1]+=x*g*min(1,1+pan)
def env(n,a,r):
    e=np.ones(n);a=min(n//2,int(a*SR));r=min(n//2,int(r*SR));e[:a]=np.linspace(0,1,a);e[n-r:]=np.linspace(1,0,r)**1.5;return e
def mar(m,d=.9): t=T(d); return (np.sin(2*np.pi*f(m)*t)*np.exp(-t*6.5)+.32*np.sin(2*np.pi*f(m)*3.93*t)*np.exp(-t*24)+.1*np.sin(2*np.pi*f(m)*9.2*t)*np.exp(-t*60))*env(len(t),.002,.1)
def bell(m,d=1.6): t=T(d); return (np.sin(2*np.pi*f(m)*t)*np.exp(-t*3)+.4*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*6))*env(len(t),.002,.2)
def pizz(m): t=T(.4); return (np.sin(2*np.pi*f(m)*t)+.5*np.sin(4*np.pi*f(m)*t)*np.exp(-t*14))*np.exp(-t*9)*env(len(t),.003,.05)
def saw(m,d,cut,det=(-.1,0,.1)):
    t=T(d); x=sum(2*((f(m+q)*t+R.random())%1)-1 for q in det)/len(det); return filt(x,cut)
def strs(m,d,cut=1600): x=saw(m,d,cut); return x*env(len(x),.12,.3)
def brass(m,d): x=saw(m,d,2100,(-.05,.05)); return x*env(len(x),.03,.12)
def kick(): t=T(.28); return np.sin(2*np.pi*(52*t+60*(1-np.exp(-t*35))/35))*np.exp(-t*13)
def clap(): t=T(.14); return filt(R.standard_normal(len(t)),[900,4500],'band')*np.exp(-t*32)
def shk(): t=T(.06); return filt(R.standard_normal(len(t)),6500,'high')*np.exp(-t*70)
CH=[(48,[64,67,72]),(45,[64,69,72]),(53,[65,69,72]),(55,[67,71,74])]
MEL=[76,None,79,76,72,None,74,76, 77,None,76,74,72,None,69,72, 77,76,74,None,72,74,76,None, 74,None,79,None,83,79,77,74]
def groove(a,b,lv=1,drums=1,warm=0,mel=1,shift=0):
    k=0
    while a+k*.25<b-.04:
        t=a+k*.25;bar=(k//8+shift)%4;r,c=CH[bar];s=k%8
        put(mar([c[0],c[2],c[1],c[2],c[0],c[2],c[1],c[2]][s]-0),t,.15*lv,.35*(-1)**k)
        if mel:
            m=MEL[((bar)*8+s)%32]
            if m: put(mar(m+0),t,.27*lv,-.12)
        if s in(0,3,4,6): put(pizz(r-(0 if s!=6 else -7)),t,.34*lv)
        put(shk(),t,.05*lv*(1 if s%2 else .6),.4)
        if drums:
            if s in(0,4) or(s==7 and drums>1): put(kick(),t,.42*lv)
            if s in(2,6): put(clap(),t,.13*lv,.1)
        if warm and s==0:
            d=min(2.1,b-t+.15)
            for q in c: put(strs(q-12,d),t,.085*warm,(q-68)*.05)
            put(strs(r-12,d,500),t,.13*warm)
        k+=1
groove(.0,8.15,.85,0); groove(8.2,16.6,1,1,0,1)
# қауіпті толқын
for i,t in enumerate(np.arange(16.75,21.3,.25)): put(pizz([36,36,39,36,42,41,39,36][i%8]+0),t,.42); put(shk(),t,.05); (i%4==0) and put(kick(),t,.5)
n=T(3.2); g=saw(33,3.2,500,(-.2,0,.25))*(.6+.4*np.sin(2*np.pi*27*n))*np.linspace(.3,1,len(n))*env(len(n),.3,.05); put(g,18.25,.30)
i=int(21.45*SR); mus[i:int(24.5*SR)]=0; mus[i-1200:i]*=np.linspace(1,0,1200)[:,None]
groove(24.52,34.4,1,2); groove(34.4,42.45,1,2,1,1)
for t,m,d in((34.42,60,.22),(34.67,64,.22),(34.92,67,.22),(35.17,72,.7),(35.9,71,.2),(36.1,72,.4)): put(brass(m,d),t,.17); put(brass(m-12,d),t,.13)
# шаршаған жасуша
for i,(t,m) in enumerate(zip(np.arange(42.6,44.8,.37),(72,71,69,67,65,64))): put(mar(m-12,1.2),t,.34)
for q in(53,57,60): put(strs(q,2.2,900),42.6,.10)
groove(44.87,51.65,1,2,.6); 
groove(51.7,58.6,.8,0,1.2)
for t,m in((58.62,72),(58.87,76),(59.12,79),(59.37,84)): put(bell(m),t,.18); put(mar(m),t,.25)
for q in(36,48,55,60,64,67,72): put(strs(q,DUR-59.62,2000)*np.exp(-T(DUR-59.62)[:int((DUR-59.62)*SR)]*.9),59.62,.13); put(mar(q+12,1.5),59.62,.16)
put(bell(84),59.62,.2); put(bell(88),59.72,.12)
rev=np.zeros_like(mus)
for d,g in((.029,.2),(.043,.16),(.067,.12),(.101,.08)): k=int(d*SR); rev[k:]+=mus[:-k,::-1]*g
rev[int(21.47*SR):int(24.5*SR)]*=.6; mus+=rev
# ---- синтез эффектілер
def F(x,t,g,pan=0): put(x,t,g,pan,fx2)
def hiss(d,a=.02): t=T(d); x=filt(R.standard_normal(len(t)),[2500,9500],'band')*(1+.35*np.sin(2*np.pi*13*t)); return x*env(len(t),a,d*.6)
def sweep(fr,dec=0): t=np.arange(len(fr))/SR; ph=2*np.pi*np.cumsum(fr)/SR; return (np.sin(ph)+.25*np.sin(2*ph))*np.exp(-t*dec)*env(len(fr),.008,.04)
def boing(b=170,d=.6): t=T(d); return sweep(b*(1+.9*np.exp(-t*5))*(1+.22*np.sin(2*np.pi*(15-6*t)*t)),4.5)
def squeak(b): t=T(.2); return sweep(b*(1+.35*np.sin(np.pi*t/.2)+.04*np.sin(2*np.pi*38*t)),3)
def bloop(b): t=T(.16); return sweep(b*(1+1.4*(t/.16)**1.5),6)
def slide(a,b,d): t=T(d); return sweep(a*(b/a)**((t/d)**.8)*(1+.012*np.sin(2*np.pi*7*t)))
def crunch():
    x=np.zeros(int(.34*SR))
    for k in range(26):
        i=int(R.random()**1.4*.26*SR);b=filt(R.standard_normal(1100),[900+R.random()*1500,6500],'band')*np.exp(-np.arange(1100)/220);x[i:i+1100]+=b*(1-k/40)
    return x
F(hiss(1.0),1.06,.30); F(hiss(2.6,.3),1.6,.07); F(hiss(1.9,.05),5.3,.26); 
for i in range(26): t=1.2+R.random()*5.7; F(bloop(260+R.random()*500),t,.05,R.random()*.8-.4)
for i in range(34): t=8.6+R.random()*12; F(bloop(200+R.random()*420),t,.035,R.random()*.8-.4)
for t,b in((14.1,1250),(14.35,1500),(14.62,1050),(14.8,1700),(15.02,1400),(15.2,1800)): F(squeak(b),t,.10,R.random()*.6-.3)
F(boing(150,.85),21.5,.34); F(boing(210,.7),23.76,.42)
for k in range(17):
    t=29.45+k*.29; x=T(.13); F(filt(R.standard_normal(len(x)),[700,5200],'band')*np.exp(-x*22),t,.17,.4*(-1)**k)
    if k%3==1: F(bloop(150+k*8),t+.1,.14)
JM=[36.5,36.85,37.2,37.5,37.75,38.1,38.35,38.7,38.95]
for i,t in enumerate(JM): F(boing([170,215,190,240,180,225,200,255,190][i],.42),t,.24,[-.5,.5,0,-.6,.5,0,-.4,.6,.1][i])
F(slide(1500,420,1.7),39.5,.085); F(slide(900,1500,.35),41.5,.05)
F(slide(420,230,.6),43.7,.06); F(bell(91),46.72,.22)
for t in(48.6,49.05,49.5,49.95,50.4): x=T(.09); F(np.sin(2*np.pi*1150*x)*np.exp(-x*60)+.6*filt(R.standard_normal(len(x)),3000)*np.exp(-x*90),t,.16)
F(crunch(),55.95,.95); F(crunch(),56.45,.3); F(crunch(),56.8,.22)
E=[(.52,'props-drip',.5),(1.05,'props-drip',.7),(5.3,'props-drip',.7),(2.17,'pop-medium-in',.45),(2.33,'pop-medium-in',.45),(2.49,'pop-medium-in',.45),(7.1,'move-zoom-out',.6),(7.75,'pop-large-bubble',.45),(8.22,'whoosh-medium-medium',.5),(9.99,'impact-medium-soft',.6),
(12.35,'props-splash',.6),(12.7,'shimmer-short-sparkle',.5),(13.23,'props-splash',.6),(13.6,'shimmer-short-sparkle',.5),(14.2,'props-splash',.35),(14.45,'props-splash',.35),(14.7,'props-splash',.35),(15.32,'appear-poof',.6),(15.45,'shimmer-long-sparkle',.6),
(16.67,'transform-grow',.5),(18.15,'whoosh-slow-hard',.55),(20.45,'whoosh-medium-hard',.4),(21.44,'impact-deep-firm',.6),(24.5,'move-zoom-in',.7),(26.42,'whoosh-fast-soft',.4),(27.05,'pop-small-in',.4),(27.25,'pop-small-in',.4),(27.5,'pop-small-in',.4),(27.7,'pop-small-in',.4),(28.08,'notification-success-sparkle',.45),(28.95,'whoosh-medium-medium',.45),(32.86,'impact-medium-soft',.6),
(34.5,'transform-inflate',.4),(35.65,'shimmer-long-bright',.55),(36.4,'whoosh-fast-medium',.4),(39.3,'whoosh-slow-soft',.5),(42.5,'transform-deflate',.45),(44.9,'props-page-turn',.6),(45.2,'foley-paper-slide',.7),(45.46,'props-page-turn',.6),(45.72,'foley-paper-slide',.7),(45.98,'props-page-turn',.6),(45.64,'pop-large-in',.4),(46.66,'zip-in-medium',.5),(47.45,'click-clap-firm',1.0),(47.5,'shimmer-short-bright',.5),(48.06,'whoosh-fast-soft',.4),(50.92,'shimmer-long-sparkle',.6),(51.7,'whoosh-medium-soft',.45),(56.6,'move-zoom-in',.35),(58.4,'move-zoom-out',.4),(58.63,'pop-large-in',.6),(59.62,'shimmer-long-soft',.4)]
fx=np.zeros(N,np.float32); kit.extra(fx,[dict(id=i,t=t,vol=g) for t,i,g in E],.45)
e=np.sqrt(sosfiltfilt(butter(1,6,fs=SR,output='sos'),v**2).clip(0)); d=sosfiltfilt(butter(1,2.5,fs=SR,output='sos'),np.clip(e/.07,0,1)).clip(0,1)
mg=(.62*(1-.52*d))[:,None]; q=(1-.35*d)[:,None]
out=np.tanh((v[:,None]+mus*mg+(fx[:,None]+fx2)*q)*.95)
rms=lambda x,a,b:float(np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))+1e-9)
for a,b in((0,8),(8.5,16.5),(17,21.3),(25,34),(35,42),(42.7,44.7),(45,51.5),(52.5,59)): print(a,b,'дауыс/музыка %.1f  дауыс/эффект %.1f дБ'%(20*np.log10(rms(v,a,b)/rms((mus*mg).mean(1),a,b)),20*np.log10(rms(v,a,b)/rms(((fx[:,None]+fx2)*q).mean(1),a,b))))
wavfile.write(W+'/mix.wav',SR,(out*32000).astype(np.int16)); print(DUR,abs(out).max())
