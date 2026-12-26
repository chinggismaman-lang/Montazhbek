"""Музыка (синтез) + sfx кітапханасы + дауыс -> .matin/tungi/mix.wav"""
import sys,json,os,numpy as np
from scipy.signal import butter,sosfilt,sosfiltfilt
from scipy.io import wavfile
sys.path.insert(0,'sfx'); import kit
W=sys.argv[1]; SR=48000
sr,v=wavfile.read(W+'/voice.wav'); v=v.astype(np.float32)/32768; N=len(v); DUR=N/SR
mus=np.zeros((N,2),np.float32); R=np.random.default_rng(3)
f=lambda m:440*2**((m-69)/12)
def filt(x,c,kind='low',o=2): return sosfilt(butter(o,c,kind,fs=SR,output='sos'),x)
def put(x,t,g=1,pan=0,buf=mus):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)]; buf[i:i+len(x),0]+=x*g*min(1,1-pan); buf[i:i+len(x),1]+=x*g*min(1,1+pan)
def env(n,a,r): 
    e=np.ones(n);a=min(n//2,int(a*SR));r=min(n//2,int(r*SR));e[:a]=np.linspace(0,1,a);e[n-r:]=np.linspace(1,0,r)**1.5;return e
def saw(m,d,det=(-.08,0,.07),cut=2500,vib=0):
    t=np.arange(int(d*SR))/SR;x=0
    for q in det:
        ph=f(m+q)*t+R.random()+(vib*np.sin(2*np.pi*5.5*t)*f(m)*.0012 if vib else 0); x=x+2*(ph%1)-1
    return filt(x/len(det),cut)
def strings(m,d,cut=2200): x=saw(m,d,(-.13,-.05,.04,.12),cut); return x*env(len(x),.09,.25)
def spic(m,d=.2): x=saw(m,d,(-.09,.08),3200); return x*np.exp(-np.arange(len(x))/SR*14)*env(len(x),.004,.03)
def brass(m,d,cut=1900):
    x=saw(m,d,(-.05,.05),cut*2,1); t=np.arange(len(x))/SR; k=np.clip(t/.09,0,1); y=filt(x,cut*.6)*(1-k)+filt(x,cut*1.3)*k; return y*env(len(x),.03,.12)
def taiko(p=1):
    t=np.arange(int(.9*SR))/SR; ph=2*np.pi*(58*t+38*(1-np.exp(-t*22))/22); return (np.sin(ph)*np.exp(-t*5.5)+filt(R.standard_normal(len(t)),900)*np.exp(-t*45)*.9)*p
def snare(): 
    t=np.arange(int(.16*SR))/SR; return (filt(R.standard_normal(len(t)),1400,'high')*.55+np.sin(2*np.pi*190*t)*.5)*np.exp(-t*30)
def crash(d=2.2): t=np.arange(int(d*SR))/SR; return filt(R.standard_normal(len(t)),4200,'high')*np.exp(-t*2.2)*.5
def pizz(m): 
    t=np.arange(int(.38*SR))/SR; return (np.sin(2*np.pi*f(m)*t)+.5*np.sin(4*np.pi*f(m)*t)*np.exp(-t*14)+.22*np.sin(6*np.pi*f(m)*t)*np.exp(-t*25))*np.exp(-t*11)*env(len(t),.002,.04)
def tick(hi): t=np.arange(int(.05*SR))/SR; return (np.sin(2*np.pi*(2500 if hi else 1800)*t)*.6+filt(R.standard_normal(len(t)),3000,'high')*.5)*np.exp(-t*120)
def tense(a,b,g=1):
    t=a;i=0
    while t<b-.05:
        put(saw([38,38,41,38,38,38,44,43][i%8]-0,.22,(-.06,.06),420)*np.exp(-np.arange(int(.22*SR))/SR*9),t,.5*g)
        if i%4==0: put(taiko(),t,.34*g)
        if i%2==1: put(filt(R.standard_normal(1800),7000,'high')*np.exp(-np.arange(1800)/300),t,.07*g,.3)
        t+=.25;i+=1
    n=int((b-a)*SR); x=(strings(50,b-a,900)+strings(56,b-a,900))*np.linspace(.35,1,n); put(x,a,.10*g)
# A кернеу
for i in range(int(8.8/.5)): put(tick(i%2==0),i*.5,.34 if i<6 else .18,(-.25 if i%2 else .25))
tense(0,8.7,.8)
# B эпика: D A Bm G, 120 bpm
A0=8.85; CH=[(38,[62,66,69]),(45,[61,64,69]),(47,[62,66,71]),(43,[62,67,71])]
MEL=[(0,69,1),(1,74,1.5),(2.5,73,.5),(3,71,.5),(3.5,73,.5),(4,74,1),(5,78,1.5),(6.5,76,.5),(7,74,1),(8,76,1),(9,81,2),(11,78,1),(12,79,1.5),(13.5,78,.5),(14,76,1),(15,73,1)]
END=37.75; bars=15
for b in range(bars):
    t=A0+b*2; r,c=CH[b%4]
    if t>=END: break
    lv=.55+.45*min(1,b/12); hi=b>=9; top=b>=12
    for q in c: put(strings(q-(0 if hi else 12),2.15,1500+b*110),t,.105*lv,(q-66)*.05)
    if top:
        for q in c: put(strings(q+12,2.15,3600),t,.06)
    put(strings(r,2.1,600),t,.26*lv); put(strings(r-12,2.1,300),t,.2*lv)
    for k in range(8): put(spic([c[0],c[2],c[1],c[2]][k%4]+(12 if hi else 0)),t+k*.25,.20*lv,.35*(-1)**k)
    for k in ([0,1.0,1.5] if b<4 else [0,.5,.75,1.0,1.5,1.75]): put(taiko(),t+k,.42*lv*(1 if k in(0,1.) else .6))
    if 5<=b: 
        for k in np.arange(0,2,.125 if b in(8,12) else .25): put(snare(),t+k,.13*lv*(1 if k%.5==0 else .55),.1)
    if b in(0,5,10,13,14): put(crash(),t,.28)
for rep in range(4):
    if rep==0: continue
    for (bt,m,d) in MEL:
        t=A0+rep*8-2*0+bt*.5
        if t+.1<END and t>=A0+8: put(brass(m-(12 if rep<2 else 0),min(d*.5+.05,END-t+.3)),t,.15 if rep<3 else .2); 
        if rep==3 and t<END: put(brass(m-12,d*.5+.05),t,.12)
# музыка "тоқтап қалады" (tape stop)
i0,i1=int(37.55*SR),int(38.05*SR); n=i1-i0; k=np.linspace(0,1,n); pos=i0+np.cumsum(1-k)
for c in(0,1): mus[i0:i1,c]=np.interp(pos,np.arange(N),mus[:,c])*(1-k)**.5
mus[i1:int(50.4*SR)]=0
# 1 секунд: жүрек соғысы
for t in(38.25,38.5,39.0,39.25): put(taiko(),t,.3)
# винил scratch
n=int(.75*SR); t=np.arange(n)/SR; sp=np.interp(t,[0,.1,.2,.3,.42,.75],[1,2.6,.5,3.0,1.2,.05]); ph=np.cumsum(sp)/SR
scr=(filt(R.standard_normal(n),[500,5000],'band')*sp*.35+np.sign(np.sin(2*np.pi*330*ph))*.25+np.sin(2*np.pi*620*ph)*.35)*env(n,.005,.12)
put(filt(scr,300,'high'),39.36,.75)
# мұңлы тромбон
def trom(m,d,fall=0):
    n=int(d*SR);t=np.arange(n)/SR; mm=m-fall*(t/d)**2+.25*np.sin(2*np.pi*5.5*t)*(t>.15); ph=np.cumsum(f(mm))/SR; x=2*(ph%1)-1
    w=np.clip(np.sin(np.pi*np.clip(t/min(d,.42),0,1)),0,1); lo=filt(x,500);hi=filt(x,1700); return (lo*(1-w)+hi*w)*env(n,.03,.12)
for t,m,d,q in[(45.0,58,.34,0),(45.38,57,.34,0),(45.76,56,.34,0),(46.14,55,1.25,1.2)]: put(trom(m,d,q),t,.5)
for t,m,d,q in[(49.95,50,.24,0),(50.18,46,.45,1.5)]: put(trom(m,d,q),t,.42)
# C пиццикато
C0=50.75;bt=.27;L=[62,65,69,65,61,64,69,64,60,63,67,63,58,62,65,61];B=[38,45,37,45,36,43,34,33]
i=0
while C0+i*bt<59.75:
    t=C0+i*bt; put(pizz(L[i%16]+(12 if i%32>15 else 0)),t+(.03 if i%2 else 0),.27,.3*(-1)**i)
    if i%2==0: put(pizz(B[(i//2)%8]+12),t,.38)
    if i%8==6: put(pizz(L[i%16]+13),t+bt/2,.2,.4)
    i+=1
# D қайтадан кернеу -> loop
tk=60.68-.5+.002
t=DUR-.0
i=1
while t-.5*i>60.5: put(tick(i%2==0),t-.5*i,.18 if t-.5*i<66.9 else .34,(-.25 if i%2 else .25)); i+=1
base=DUR-4*np.floor((DUR-61.6)/4); base=DUR-6.0
tense(base,DUR-.02,.7)
# кеңсе шуы
n=int(9.9*SR);bab=sum(filt(R.standard_normal(n),[c,c*1.6],'band')*np.clip(np.interp(np.arange(n)/SR,np.arange(0,11,.13),R.random(85)**2),0,1) for c in(300,500,800,1300)); put(bab*env(n,.4,.5),18.7,.10)
rev=np.zeros_like(mus)   # жеңіл жаңғырық
for d,g in((.031,.22),(.047,.18),(.071,.14),(.113,.1),(.167,.07)): i=int(d*SR); rev[i:]+=mus[:-i,::-1]*g
gate=np.ones(N);gate[int(38.05*SR):int(38.2*SR)]=0; mus+=rev*gate[:,None]
# ---- эффектілер
E=[(0,'time-clock',.0),(1.52,'whoosh-medium-medium',.6),(3.27,'whoosh-fast-medium',.6),(3.75,'pop-small-bubble',.35),(4.2,'pop-small-bubble',.35),(5.1,'whoosh-slow-medium',.6),(5.5,'shimmer-long-soft',.4),(6.95,'reverse-whoosh-medium-strong',.7),(6.98,'boom-hit-strong',.8),(8.84,'riser-1s-strong',.5),
(8.88,'cinematic-drum-big',.75),(10.8,'impact-heavy-firm',.6),(12.14,'whoosh-fast-hard',.6),(12.3,'pop-large-in',.6),(13.89,'whoosh-fast-hard',.6),(14.05,'pop-large-in',.6),(15.09,'whoosh-fast-hard',.6),(15.25,'pop-large-in',.6),(16.99,'whoosh-fast-hard',.6),(17.15,'pop-large-in',.6),(17.75,'whoosh-fast-medium',.5),(18.0,'pop-large-bubble',.6),
(18.42,'pop-large-out',.6),(18.98,'move-zoom-in',.7),(19.75,'writing-marker-draw',.6),(20.95,'writing-marker-write',.7),(22.1,'whoosh-medium-hard',.55),(25.35,'whoosh-medium-hard',.6),(25.75,'shimmer-long-sparkle',.6),(27.42,'impact-medium-hard',.7),(27.45,'notification-success-sparkle',.4),
(28.4,'whoosh-fast-medium',.5),(30.1,'swish-medium',.5),(31.12,'click-toggle-on-firm',.9),(31.18,'shimmer-short-bright',.5),(32.0,'whoosh-fast-soft',.5),(32.7,'shimmer-medium-sparkle',.45),(33.68,'impact-medium-firm',.5),(33.85,'impact-medium-firm',.5),(34.0,'time-clock-fast',.4),(34.85,'impact-deep-hard',.7),(36.18,'cinematic-drum-massive',.75),(36.4,'celebration-popper',.45),(36.88,'boom-hit-medium',.6),(37.7,'whoosh-medium-soft',.5),
(39.5,'impact-deep-hard',.8),(41.0,'time-alarm',.85),(41.05,'phone-vibrate-table',.6),(42.62,'whoosh-medium-medium',.5),(44.2,'appear-poof',.8),(44.5,'appear-poof',.8),(47.77,'pop-medium-bubble',.5),(49.02,'impact-medium-soft',.6),
(50.9,'move-zoom-in',.6),(53.15,'mechanical',0),(53.16,'impact-heavy-hard',.95),(53.17,'click-latch-firm',.8),(53.45,'phone-vibrate-table',.4),(53.62,'click-toggle-off-firm',.9),(55.75,'foley-paper-slide',.7),(56.6,'writing-marker-tick',.7),(56.72,'writing-marker-tick',.7),(58.3,'foley-paper-slide',.8),(59.07,'pop-large-in',.6),
(59.9,'whoosh-fast-soft',.5),(60.4,'foley-paper-touch',.3),(60.5,'whoosh-medium-soft',.5),(61.7,'bass-sub-drop-short',.5),(61.8,'pop-medium-bubble',.5),(61.95,'pop-medium-bubble',.3),(62.72,'pop-large-bubble',.6),(62.75,'shimmer-short-bright',.4),(63.57,'whoosh-fast-medium',.5),(64.92,'pop-large-in',.8),(66.2,'whoosh-medium-medium',.6),(66.9,'whoosh-fast-soft',.4),(67.05,'pop-medium-in',.8)]
fx=np.zeros(N,np.float32); kit.extra(fx,[dict(id=i,t=t,vol=g) for t,i,g in E if g>0],.5)
# сирена + beep
def tone(fr,t0,g=1): put((np.sin(2*np.pi*np.cumsum(fr)/SR)+.3*np.sign(np.sin(2*np.pi*np.cumsum(fr)/SR)))*env(len(fr),.02,.06),t0,g,buf=sir)
sir=np.zeros((N,2),np.float32); t=np.arange(int(1.75*SR))/SR; tone(700+260*np.sin(2*np.pi*2.2*t),7.0,.13)
tone(np.full(int(.11*SR),1250.),53.66,.25); tone(np.full(int(.16*SR),830.),53.8,.25)
# ---- ducking + микс
e=np.sqrt(sosfiltfilt(butter(1,6,fs=SR,output='sos'),v**2).clip(0)); d=np.clip(e/.07,0,1); d=sosfiltfilt(butter(1,2.5,fs=SR,output='sos'),d).clip(0,1)
rms=lambda x,a,b:float(np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))+1e-9)
mg=.62*(1-.56*d)*np.interp(np.arange(N)/SR,[33,34,37.2,37.5,45,45.4,47.6,47.8],[1,.75,.75,1,1,.72,.72,1])
mg=mg[:,None]
out=v[:,None]*1.0+mus*mg+(fx[:,None]*(1-.3*d)[:,None])+sir
out=np.tanh(out*.95)
for a,b,nm in((0,8.8,'A'),(9,18,'B1'),(18.5,28,'B2'),(33,37.5,'B3'),(45,47.4,'тромбон'),(51,59,'пицц'),(62,67,'D')): print(nm,'дауыс/музыка дБ: %.1f'%(20*np.log10(rms(v,a,b)/rms((mus*mg).mean(1),a,b))))
wavfile.write(W+'/mix.wav',SR,(out*32000).astype(np.int16)); print('peak',abs(out).max(),DUR)
