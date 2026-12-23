"""Өзіміз жазған қоңыраулы әуен + эффектілер + дауыс -> .matin/zhana-zhyl/mix.wav"""
import numpy as np,wave,subprocess
SR=48000;DUR=34.0;N=int(DUR*SR);WD='.matin/zhana-zhyl';rg=np.random.default_rng(7)
B=60/120; bus=np.zeros((N+SR*4,2)); fx=np.zeros((N+SR*4,2))
def put(b,x,t,g,pan=0):
    i=int(t*SR)
    if i>=N:return
    x=x[:len(b)-i]; b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2); b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
f=lambda m:440*2**((m-69)/12)
def bell(m,d=1.6):
    t=np.arange(int(d*SR))/SR;F=f(m)
    return (np.sin(2*np.pi*F*t)*np.exp(-t*3)+.45*np.sin(2*np.pi*F*2.0*t)*np.exp(-t*5)+.22*np.sin(2*np.pi*F*4.07*t)*np.exp(-t*9))*np.minimum(1,t/.003)
def pluck(m,d=.45):
    t=np.arange(int(d*SR))/SR;F=f(m)
    return sum(np.sin(2*np.pi*F*k*t)/k**1.6*np.exp(-t*(6+2*k)) for k in range(1,6))*np.minimum(1,t/.004)
def pad(m,d):
    t=np.arange(int(d*SR))/SR;e=np.minimum(1,t/.35)*np.minimum(1,(d-t)/.4)
    return sum(np.sin(2*np.pi*f(m)*(1+q)*t+q*900) for q in(-.002,0,.002))*e/3
def noise(d,lo,hi):
    n=int(d*SR);X=np.fft.rfft(rg.standard_normal(n));q=np.fft.rfftfreq(n,1/SR);X[(q<lo)|(q>hi)]=0;x=np.fft.irfft(X,n);return x/np.abs(x).max()
jing=noise(.16,6000,13000)*np.exp(-np.arange(int(.16*SR))/SR*32)
C={'G':(43,[67,71,74]),'Em':(40,[64,67,71]),'C':(48,[64,67,72]),'D':(38,[66,69,74]),'Am':(45,[64,69,72])}
prog=['G','Em','C','D','G','Em','Am','D','G','C','G','D','Em','C','D','G','G']
# әуен: (нота, ұзақтығы — ширек)
mel=[[(74,1),(79,1),(78,.5),(79,.5),(83,1)],[(79,1),(76,1),(79,2)],[(76,.5),(79,.5),(84,1),(83,1),(79,1)],[(81,1.5),(78,.5),(74,2)],
[(74,1),(79,1),(78,.5),(79,.5),(83,1)],[(86,1),(83,1),(79,2)],[(81,.5),(83,.5),(84,1),(81,1),(76,1)],[(78,1),(81,1),(86,2)],
[(83,1),(83,.5),(84,.5),(86,2)],[(84,1),(79,.5),(76,.5),(79,2)],[(83,1),(81,.5),(79,.5),(74,2)],[(78,.5),(79,.5),(81,1),(74,2)],
[(76,1),(79,1),(83,2)],[(84,.5),(83,.5),(79,1),(76,2)]]
mel+=[[(78,.5),(79,.5),(81,1),(84,1),(86,1)],[(91,1),(86,.5),(83,.5),(79,2)],[(91,4)]]
for b,(c,m) in enumerate(zip(prog,mel)):
    t0=b*4*B;root,tr=C[c];last=b==16
    for n in tr: put(bus,pad(n-12,4*B+.3),t0,.075,(n%3-1)*.4)
    if last:
        for n in [43,55]+tr+[79,83]: put(bus,bell(n,2.4),t0,.2)
    else:
        for k in range(4):
            put(bus,pluck(root if k%2==0 else root+7 if root<45 else root-5),t0+k*B,.36)
            for n in tr: put(bus,pluck(n,.3),t0+(k+.5)*B,.07,.35)
        for k in range(8): put(bus,jing,t0+k*B/2,.13 if k%2==0 else .07,-.3)
    t=t0
    for n,d in m:
        put(bus,bell(n),t,.2,.12); put(bus,bell(n+12,.8),t,.05,-.4); t+=d*B
# реверб
ir=rg.standard_normal((int(1.3*SR),2))*np.exp(-np.arange(int(1.3*SR))/SR*4.5)[:,None];ir/=np.sqrt((ir**2).sum(0))
L=len(bus)+len(ir)
for c in(0,1): bus[:,c]+=.22*np.fft.irfft(np.fft.rfft(bus[:,c],L)*np.fft.rfft(ir[:,c],L),L)[:len(bus)]
# эффектілер: ауысу жылтыры, шам, отшашу
for t in(4.6,10.4,16.0,21.8,27.6):
    w=noise(.7,900,7000);w*=np.sin(np.pi*np.linspace(0,1,len(w)))**2;put(fx,w,t-.15,.16)
    for k in range(6):put(fx,bell(91+[0,4,7,12,16,19][k],.6),t+k*.05,.035,k/6-.4)
for k in range(9):put(fx,bell(79+k*2,.7),10.5+k*.17,.05,(-1)**k*.5)
for d,x in((.1,240),(.7,840),(1.4,540),(2,180),(2.5,900),(3.1,380),(3.8,780),(4.4,240),(5,850)):
    T=27.6+d;a=np.arange(int(1.1*SR))/SR;pan=(x/540-1)*.7
    put(fx,noise(1.1,40,900)*np.exp(-a*7),T,.30,pan);cr=noise(1.1,3000,11000)*np.exp(-a*3.2)*(rg.random(len(a))>.996);put(fx,np.convolve(cr,np.exp(-np.arange(300)/50))[:len(a)],T+.12,.35,pan)
r=wave.open(WD+'/vo.wav');v=np.frombuffer(r.readframes(r.getnframes()),'<i2')/32768;v=np.pad(v,(0,max(0,N-len(v))))[:N]
rms=lambda x:np.sqrt((x**2).mean())
act=np.abs(v)>.02;v*=.13/rms(v[act])
env=np.convolve(act.astype(float),np.ones(SR//3)/(SR//3),'same');duck=1-.62*np.clip(env*2.5,0,1);k=SR//8;duck=np.convolve(np.pad(duck,k,'edge'),np.ones(k)/k,'same')[k:-k]
m=bus[:N]*(.085/rms(bus[:N]));out=(m+fx[:N]*.6)*duck[:,None]+v[:,None]
out[-int(1.0*SR):]*=np.linspace(1,0,int(1.0*SR))[:,None]
out=np.tanh(out*1.1)/1.1
print('дауыс/музыка дБ (сөйлегенде):',round(20*np.log10(rms(v[act])/rms((m*duck[:,None])[act])),1))
with wave.open(WD+'/mix.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
