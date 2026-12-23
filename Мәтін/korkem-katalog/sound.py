"""Музыка + дыбыс эффектілері + дауыс -> mix.wav (бәрі синтез, авторлық құқық мәселесі жоқ)."""
import numpy as np,subprocess,sys,wave
SR=48000;DUR=40.4;N=int(SR*DUR);rg=np.random.default_rng(7)
here,out=sys.argv[1],sys.argv[2]
mus=np.zeros((N,2));fx=np.zeros((N,2))
def add(b,x,t,v=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:N-i]*v;b[i:i+len(x),0]+=x*(1-max(0,pan));b[i:i+len(x),1]+=x*(1+min(0,pan))
T=lambda d:np.arange(int(SR*d))/SR
f=lambda m:440*2**((m-69)/12)
def pluck(m,d=.7,br=1):
    t=T(d);w=2*np.pi*f(m)*t;return (np.sin(w)+.45*br*np.sin(2*w)*np.exp(-6*t)+.2*br*np.sin(3*w)*np.exp(-10*t))*np.exp(-5.5*t)*np.minimum(1,t/.003)
def bell(m,d=1.6):
    t=T(d);w=2*np.pi*f(m)*t;return (np.sin(w)+.35*np.sin(2.76*w)*np.exp(-5*t)+.18*np.sin(5.4*w)*np.exp(-9*t))*np.exp(-3*t)*np.minimum(1,t/.002)
def bp(x,lo,hi):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);X*=1/(1+(lo/np.maximum(q,1))**4)/(1+(q/hi)**4);return np.fft.irfft(X,len(x))
def noise(d,lo,hi):
    x=bp(rg.standard_normal(int(SR*d)),lo,hi);return x/np.abs(x).max()
def sweep(a,b,d,sh=1):
    t=T(d);q=a*(b/a)**((t/d)**sh);return np.sin(2*np.pi*np.cumsum(q)/SR)
def whoosh(d=.45,lo=400,hi=5000):
    t=T(d);return noise(d,lo,hi)*np.sin(np.pi*t/d)**2
def pops(a=380,b=900):
    t=T(.12);return sweep(a,b,.12)*np.exp(-26*t)
def paper():
    t=T(.22);return noise(.22,1800,9000)*np.exp(-14*t)*(.6+.4*np.sign(np.sin(2*np.pi*31*t)))
def click():
    t=T(.05);return (np.sin(2*np.pi*1700*t)+.5*noise(.05,2000,8000))*np.exp(-110*t)
def thud():
    t=T(.5);return sweep(130,45,.5,.5)*np.exp(-9*t)+.35*noise(.5,80,900)*np.exp(-14*t)
# ── музыка
C=[60,64,67];Am=[57,60,64];F=[53,57,60];Gc=[55,59,62]
for k in range(12):   # түн: музыкалық қобдиша
    if k*.8<9.3:add(mus,bell([69,72,76,72,69,74,77,74,68,71,76,71][k]+0,1.8),k*.8,.32,(-1)**k*.3)
    if k%4==0 and k*.8<8:add(mus,pluck([45,50,40][k//4],2.2,.4),k*.8,.5)
def happy(t0,t1,mel=True):
    B=.5;n=int((t1-t0)/B);pr=[C,Gc,Am,F];M=[76,79,84,79, 74,79,83,79, 76,81,84,81, 77,81,84,79]
    for b in range(n+1):
        t=t0+b*B
        if t>=t1-.05:break
        ch=pr[(b//4)%4]
        add(mus,pluck(ch[0]-12+(7 if b%4==2 else 0) if b%2==0 else ch[0]-12,.5,.5),t,.62 if b%2==0 else .0)
        for j,h in enumerate(ch):add(mus,pluck(h+12,.28),t+B/2+j*.008,.2,.25)
        if mel:
            add(mus,pluck(M[b%16],.5,1.3),t,.27,-.25)
            if b%2:add(mus,pluck(M[(b+1)%16]-(0 if b%4==1 else 2 if 0 else 0),.35,1.3),t+B/2,.17,-.25)
        k=T(.18)
        if b%2==0:add(mus,sweep(120,48,.18,.5)*np.exp(-20*k),t,.55)
        else:add(mus,noise(.1,1200,6000)*np.exp(-40*T(.1)),t,.2)
        add(mus,noise(.05,6000,14000)*np.exp(-80*T(.05)),t+B/2,.12,.3)
happy(9.6,33.35);happy(36.0,39.1)
for k,m in enumerate([72,79,76,67,69]):add(mus,bell(m,1.6),33.55+k*.48,.3,(-1)**k*.3)
for j,m in enumerate([60,64,67,72,76,84]):add(mus,bell(m,1.6),39.25+j*.035,.24)
# ── эффектілер
for k in range(4):add(fx,click(),.25+k*.5,.22,.5)              # сағат
def hoot(m,d):t=T(d);return np.sin(2*np.pi*f(m)*t+.5*np.sin(2*np.pi*5*t))*np.sin(np.pi*t/d)**.7
add(fx,hoot(57,.2),.35,.2,-.3);add(fx,hoot(55,.4),.65,.2,-.3)     # үкі
add(fx,sweep(700,1500,.18)*np.sin(np.pi*T(.18)/.18),2.22,.18)    # селк ету
for k in range(14):add(fx,click(),2.45+k*.1,.13,.5)
add(fx,sweep(300,900,1.2)*np.sin(np.pi*T(1.2)/1.2)**2,2.6,.06)
for a in[4.68,5.04,5.2,5.58,5.8,6.0,7.0,7.2,7.45]:add(fx,paper(),a,.3,rg.uniform(-.6,.6));add(fx,pops(),a,.16)
for a in[6.3,6.44,6.62,6.8,7.6]:add(fx,pops(500,1300),a,.24)
add(fx,sweep(1300,220,.5),7.85,.13);add(fx,thud(),8.3,.75)
for k in range(8):add(fx,paper(),8.05+k*.05,.22,rg.uniform(-.6,.6))
add(fx,sweep(350,900,.16)*np.exp(-6*T(.16)),8.42,.3)             # жалауша
def magic(t,v=.13):
    for k,m in enumerate([76,79,83,84,88,91,96]):add(fx,bell(m,1),t+k*.045,v,(-1)**k*.4)
add(fx,whoosh(.6,300,7000),9.2,.5);magic(9.55,.16)
d=2.1;x=noise(d,500,4000)*np.sin(np.pi*T(d)/d)**.6*(.7+.3*np.sin(2*np.pi*9*T(d)));add(fx,x,9.75,.2)   # сору
for i in range(0,26,2):add(fx,pops(500+i*25,1100+i*40),10.35+i*.07,.13)
for a in(11.6,11.72):add(fx,whoosh(.14,900,8000),a,.32)
add(fx,whoosh(.6),11.95,.3);add(fx,pops(),12.7,.35);add(fx,pops(500,1200),13.95,.3);add(fx,whoosh(1.4,500,2500),13.4,.12)
for a in(15.42,22.4,28.32,33.42,35.95):add(fx,whoosh(.5),a-.25,.42)
for k,a in enumerate([15.75,16.85,17.75,18.6,19.25,19.95]):add(fx,pops(330+k*50,800+k*110),a,.45);add(fx,bell([72,74,76,79,81,84][k],.8),a,.16);add(fx,whoosh(.3),a+.4,.16)
add(fx,thud(),20.72,.4);magic(20.74)
for i in range(6):add(fx,click(),22.9+i*.11,.3)
for a in(22.7,24.02,25.05):add(fx,click(),a,.55);add(fx,pops(700,1200),a,.2)
add(fx,whoosh(.6,400,2500),25.5,.18);add(fx,pops(300,900),26.3,.4);magic(26.92,.15)
def chirp(t):
    for k in range(3):q=T(.07);add(fx,sweep(2600,3900,.07)*np.sin(np.pi*q/.07),t+k*.1,.1,rg.uniform(-.6,.6))
for a in(26.65,27.1,27.75):chirp(a)
add(fx,pops(),28.45,.35)
for a in(29.74,30.48,31.14):add(fx,pops(600,1200),a,.3);add(fx,sweep(1000,350,.5)*np.sin(np.pi*T(.5)/.5),a+.02,.07);add(fx,thud(),a+.5,.28)
for k,m in enumerate([79,83,86]):add(fx,bell(m,.8),31.14+k*.09,.13)
add(fx,thud(),32.05,.35);magic(32.2,.13)
for a in(33.9,35.0):q=T(.8);add(fx,noise(.8,150,700)*np.sin(np.pi*q/.8)**2,a,.06)
add(fx,sweep(250,1000,.35)*np.sin(np.pi*T(.35)/.35),36.0,.16)
for a in(36.1,36.65):add(fx,pops(),a,.35)
add(fx,click(),38.7,.7);add(fx,bell(84,1.5),38.74,.3);add(fx,bell(88,1.5),38.86,.3);magic(38.9,.1)
# ── дауыс, дакинг, микс
raw=subprocess.run(["ffmpeg","-v","error","-i",here+"/voice.mp3","-af","highpass=f=70,loudnorm=I=-15:TP=-2:LRA=9","-ar",str(SR),"-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout
v=np.zeros(N);r=np.frombuffer(raw,np.float32);v[:min(N,len(r))]=r[:N]
h=SR//100;e=np.array([np.sqrt(np.mean(v[i:i+h]**2)) for i in range(0,N,h)]);e=np.convolve(np.minimum(1,e/.05),np.ones(25)/25,"same")
duck=np.interp(np.arange(N),np.arange(len(e))*h,1-.5*e)[:,None]
rms=lambda x:np.sqrt(np.mean(x**2))
mus*=.052/rms(mus);fx*=1/np.abs(fx).max()*.42
g=np.ones(N);n=int(.6*SR);g[-n:]=np.linspace(1,0,n)
m=(mus*duck+fx*(.55+.45*duck)+v[:,None])*g[:,None];m=np.tanh(m*1.0)
print("дауыс",20*np.log10(rms(v)),"музыка",20*np.log10(rms(mus*duck)),"эффект",20*np.log10(rms(fx)),"шың",np.abs(m).max())
w=wave.open(out,"wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(m,-.97,.97)*32767).astype("<i2").tobytes());w.close()
