"""Шиеленісті минимал-электроника -> ашық синтезатор + эффектілер + дауыс -> mix.wav"""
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
def bell(m,d=1.8): t=T(d); return (np.sin(2*np.pi*f(m)*t)*np.exp(-t*2.6)+.35*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*6))*env(len(t),.002,.3)
def saw(m,d,cut,det=(-.1,0,.1)):
    t=T(d); x=sum(2*((f(m+q)*t+R.random())%1)-1 for q in det)/len(det); return filt(x,cut)
def strs(m,d,cut=1600): x=saw(m,d,cut); return x*env(len(x),.12,.3)
def kick(): t=T(.34); return np.sin(2*np.pi*(46*t+90*(1-np.exp(-t*40))/40))*np.exp(-t*9)*env(len(t),.001,.05)
def hat(d=.05): t=T(d); return filt(R.standard_normal(len(t)),7500,'high')*np.exp(-t*75)
def clap(): t=T(.2); return filt(R.standard_normal(len(t)),[1000,5200],'band')*np.exp(-t*22)
def bass(m,d=.2,cut=420): x=saw(m,d,cut,(-.06,.06)); return x*env(len(x),.004,.08)
def pluck(m,d=.5): t=T(d); return (np.sin(2*np.pi*f(m)*t)+.4*np.sin(4*np.pi*f(m)*t)*np.exp(-t*12)+.15*np.sin(6*np.pi*f(m)*t)*np.exp(-t*20))*np.exp(-t*8)*env(len(t),.002,.08)
def boom(g=1,d=1.5): t=T(d); return g*(np.sin(2*np.pi*(38*t+110*(1-np.exp(-t*24))/24))*np.exp(-t*2.6)+.12*filt(R.standard_normal(len(t)),900)*np.exp(-t*16))*env(len(t),.001,.3)
B=60/116/4   # он алтылық
def pulse(a,b,lv=1,dr=1,ar=1,hs=1,cut=(380,380),up=0):
    k=0; t=a
    while t<b-.03:
        q=(t-a)/(b-a); r=[38,38,34,36][(k//16)%4]; s=k%16
        if s%4!=0 or not dr: put(bass(r+(12 if s in(7,14) else 0),B*.95,mixc(cut,q)),t,.40*lv)
        else: put(bass(r,B*.9,mixc(cut,q)),t,.24*lv)
        if dr and s%4==0: put(kick(),t,.62*lv)
        if dr>1 and s in(4,12): put(clap(),t,.15*lv,.05)
        if hs and s%2==0: put(hat(),t,.10*lv*(1.3 if s%4==2 else .6),.35)
        if hs and up and q>.4: put(hat(),t+B/2,.05*lv,-.35)
        if ar and s in(0,3,6,10,13): put(pluck([62,65,69,68,65][[0,3,6,10,13].index(s)]),t,.13*ar*lv,.45*(-1)**k)
        k+=1; t+=B*(1-up*q)
mixc=lambda c,q:c[0]+(c[1]-c[0])*q
def drone(a,b,m,g0,g1,cut):
    n=T(b-a); x=saw(m,b-a,cut,(-.14,0,.12))*(1+.25*np.sin(2*np.pi*3.1*n)); put(x*np.linspace(g0,g1,len(n))*env(len(n),.15,.08),a,1)
put(boom(.8),.02,.75)
pulse(.3,5.55,.62,0,.8,1); pulse(5.72,12.35,.85,1,.8); pulse(12.35,16.38,1,1,1,1,(380,1100)); drone(9.1,16.4,26,.06,.42,300); drone(12.3,16.4,38,.02,.18,900)
pulse(16.42,25.75,1,2,1.1,1,(500,1000)); drone(23.6,25.8,45,.05,.18,1200)
n=T(1.92); put(sosfilt(butter(2,[500,4500],'band',fs=SR,output='sos'),R.standard_normal(len(n)))*(n/1.92)**2.2*env(len(n),.05,.01),25.8,.17); drone(25.8,27.72,26,.14,.36,420)
for k in range(12): put(kick(),25.8+k*.16,.28)
# 28.45 соққы, бос кеңістік
def pad(ns,a,b,g,cut=1100,at=.4):
    for q in ns: x=strs(q,b-a,cut)*env(int((b-a)*SR),at,.5); put(x,a,g,(q-60)*.03)
pad((38,50,53,57),28.9,33.2,.09,700); pad((34,46,58,62,65),33.2,36.0,.11,1500,.25)
for t,m in((33.45,74),(33.95,77),(34.45,81),(35.1,86)): put(bell(m),t,.09,.2)
pulse(36.0,42.34,.8,2,1.2,1,(420,2000),.38); drone(36,42.35,38,.03,.21,1300); drone(38.5,42.35,44,.0,.11,1600)
drone(42.4,43.7,26,.16,.10,160)
def lead(ns,a,b,g): pad(ns,a,b,g,2600,.03)
P=[(38,(62,66,69,74)),(45,(61,64,69,73)),(47,(62,66,71,74)),(43,(62,67,71,74))]  # D A Bm G
t=43.75;k=0;BAR=16*B
while t<DUR-1.8:
    r,c=P[k%4]; e=min(t+BAR+.1,DUR-1.4); lead(c,t,e,.062); put(bass(r-12,e-t,260),t,.38)
    dr=t>48.5
    for s in range(16):
        u=t+s*B
        if u>57.55: break
        if s%2==0 or dr: put(pluck(c[(s*3)%4]+12*(s%8>3)),u,.085 if dr else .075,.5*(-1)**s)
        if u>50.7:
            if s%4==0: put(kick(),u,.52)
            if s in(4,12): put(clap(),u,.10)
            if s%4==2: put(hat(),u,.09,.3); put(bass(r,B*1.6,700),u,.26)
    t+=BAR;k+=1
for q in(38,50,57,62,66,69,74): x=strs(q,DUR-57.72,2200); put(x*np.exp(-np.arange(len(x))/SR*1.1),57.72,.075)
put(bell(86,1.7),57.78,.22); put(bell(90,1.6),57.9,.10)
mus[int(27.72*SR):int(28.45*SR)]=0; i=int(27.72*SR); mus[i-600:i]*=np.linspace(1,0,600)[:,None]
rev=np.zeros_like(mus)
for d,g in((.031,.18),(.059,.16),(.097,.13),(.173,.11),(.259,.08)): k=int(d*SR); rev[k:]+=mus[:-k,::-1]*g
rev[int(27.72*SR):int(28.45*SR)]=0; mus+=rev
# ---- синтез эффектілер
def F(x,t,g,pan=0): put(x,t,g,pan,fx2)
def ech(x,t,g,pan=0,n=5,d=.17,k=.55):
    for i in range(n): F(filt(x,5200*(.72**i)),t+i*d,g*k**i,pan*(-1)**i)
def link(): t=T(.09); return sum(np.sin(2*np.pi*q*t)*np.exp(-t*55) for q in R.uniform(1700,6200,4))/2.4+.3*filt(R.standard_normal(len(t)),3000,'high')*np.exp(-t*120)
def coinf(): t=T(.4); return (np.sin(2*np.pi*2630*t)+.7*np.sin(2*np.pi*4170*t)+.4*np.sin(2*np.pi*6110*t))*np.exp(-t*12)*env(len(t),.001,.1)
def sand(d): t=T(d); return filt(R.standard_normal(len(t)),[3500,10000],'band')*(1+.5*np.sin(2*np.pi*19*t))*env(len(t),.08,d*.5)
def beep(m=880,d=.11): t=T(d); return (np.sin(2*np.pi*m*t)+.3*np.sin(6*np.pi*m*t))*env(len(t),.004,.02)
def sweep(a,b,d): t=T(d); fr=a*(b/a)**(t/d); return np.sin(2*np.pi*np.cumsum(fr)/SR)*env(len(t),.02,.08)
def glass():
    x=np.zeros(int(1.4*SR)); t=T(1.4); x+=filt(R.standard_normal(len(t)),3500,'high')*np.exp(-t*20)*.8
    for k in range(60):
        i=int(R.random()**2*.95*SR); u=T(.25); x[i:i+len(u)]+=np.sin(2*np.pi*R.uniform(2600,9500)*u)*np.exp(-u*R.uniform(18,45))*R.uniform(.08,.35)
    return x
def shing(): t=T(1.5); return (sum(np.sin(2*np.pi*q*t+3*np.sin(2*np.pi*5*t))*np.exp(-t*r) for q,r in((3150,2.6),(4720,3.4),(6890,4.5),(8300,6)))/3+.8*filt(R.standard_normal(len(t)),5000,'high')*np.exp(-t*14))*env(len(t),.003,.4)
def step(): t=T(.13); return np.sin(2*np.pi*(70*t+50*(1-np.exp(-t*50))/50))*np.exp(-t*26)+.35*filt(R.standard_normal(len(t)),[500,3200],'band')*np.exp(-t*55)
def tick(b): t=T(.05); return np.sin(2*np.pi*b*t)*np.exp(-t*110)+.5*filt(R.standard_normal(len(t)),4000,'high')*np.exp(-t*160)
for t in np.concatenate([np.linspace(3.35,4.5,17)+R.uniform(-.02,.02,17)]): F(link(),t,.17,R.uniform(-.3,.3))
F(boom(1),5.72,.8); F(boom(.7,2.2),9.12,.6); 
for t in(10.15,10.78,11.08): F(boom(.55,.6),t,.6)
for k,t in enumerate((12.65,13.25,13.85,14.45,15.05,15.6)):
    if k%2: F(sand(.8),t+.1,.10); ech(sand(.16),t+.8,.06,.4,3)
    else:
        for j in range(3): ech(coinf(),t+.66+j*.07,.075,.4)
n=T(.2)
for t in np.arange(16.5,19.05,.32): F(beep(880 if int(t/.32)%2 else 740),t,.055)
for t in(19.25,22.0,23.62): F(boom(.8,.5),t+.05,.6)
for k in range(5): F(sweep(520,310,.17),22.25+k*.3,.022)
F(sweep(300,980,2.0),23.7,.028); F(sweep(1300,110,1.85),25.85,.07)
F(glass(),28.45,.40); F(boom(1.1,3),28.46,.95)
for t in(29.01,29.31,30.81): F(boom(.75,.8),t,.6)
F(sand(1.6),29.2,.05); F(boom(.6,1.6),31.9,.45)
x=T(6.2); w=filt(R.standard_normal(len(x)),[500,2600],'band')*(1+.6*np.sin(2*np.pi*5.3*x)*np.sin(2*np.pi*1.7*x))*env(len(x),.3,.1); F(w,36.05,.085)
for k in range(36): F((lambda t:np.sin(2*np.pi*(380+R.random()*350)*t*(1+3*t))*np.exp(-t*26))(T(.12)),36.1+R.random()*6,.07,R.uniform(-.5,.5))
t=36.1;k=0
while t<42.3: F(tick([2100,1600][k%2]),t,.17,.3*(-1)**k); k+=1; t+=.42-.31*(t-36.1)/6.2
F(sweep(200,1500,3.3),39.0,.030)
F(shing(),43.68,.32); F(boom(.8,1.6),43.76,.55); 
for t in(46.25,46.71,47.07,47.42): F(boom(.45,.45),t,.5); F(bell([74,78,81,86][(46.25,46.71,47.07,47.42).index(t)],.9),t,.09)
F(boom(.9,1.4),50.8,.7)
for k in range(60):
    t=(np.pi/2+k*np.pi+np.pi*116)/7.2
    if 51.4<t<57.4: F(step(),t,.42*(1-(t-51.4)/11),.12*(-1)**k)
F(sweep(600,90,.5),54.35,.05)
E=[(.0,'bass-808-short',.5),(1.45,'foley-fabric-slide',.4),(3.05,'whoosh-medium-soft',.45),(4.62,'mechanical-lock-heavy',.95),(5.55,'reverse-whoosh-short-soft',.45),(9.1,'bass-rumble-medium',.7),(10.05,'faller-1s-soft',.5),(12.37,'whoosh-fast-medium',.4),(15.0,'riser-1s-soft',.45),
(16.4,'impact-deep-firm',.5),(19.2,'whoosh-fast-hard',.65),(21.95,'whoosh-fast-hard',.65),(23.57,'whoosh-fast-hard',.65),(22.3,'mechanical-ratchet-heavy',.4),(25.78,'faller-2s-strong',.6),(28.46,'foley-glass-touch',.6),(33.25,'whoosh-medium-soft',.45),(33.45,'shimmer-medium-soft',.5),
(35.95,'impact-medium-firm',.5),(40.9,'riser-1s-strong',.45),(41.2,'data-decrease-medium',.4),(42.36,'digital-power-down',.55),(43.62,'whoosh-fast-hard',.7),(44.3,'impact-light-firm',.5),(44.32,'foley-plastic-touch',.8),(48.5,'whoosh-medium-soft',.4),(50.72,'whoosh-fast-medium',.5),(54.85,'pop-small-out',.5),(56.7,'pop-medium-in',.5),(57.62,'click-mouse-firm',1.3)]
fx=np.zeros(N,np.float32); kit.extra(fx,[dict(id=i,t=t,vol=g) for t,i,g in E],.45)
e=np.sqrt(sosfiltfilt(butter(1,6,fs=SR,output='sos'),v**2).clip(0)); d=sosfiltfilt(butter(1,2.5,fs=SR,output='sos'),np.clip(e/.07,0,1)).clip(0,1)
mg=(.62*(1-.52*d))[:,None]; q=(1-.35*d)[:,None]
out=np.tanh((v[:,None]+mus*mg+(fx[:,None]+fx2)*q)*.95)
rms=lambda x,a,b:float(np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))+1e-9)
for a,b in((0,5.6),(5.8,9),(9.1,16.3),(16.5,25.4),(26,27.6),(28.8,33),(33.3,36),(36.1,42.2),(42.5,44.9),(45.7,48),(48.8,51.3),(51.5,57.9)): print(a,b,'дауыс/музыка %.1f  дауыс/эффект %.1f дБ'%(20*np.log10(rms(v,a,b)/rms((mus*mg).mean(1),a,b)),20*np.log10(rms(v,a,b)/rms(((fx[:,None]+fx2)*q).mean(1),a,b))))
wavfile.write(W+'/mix.wav',SR,(out*28500).astype(np.int16)); print(DUR,abs(out).max())
