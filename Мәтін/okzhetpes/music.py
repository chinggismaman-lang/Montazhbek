"""Өзіміз жазған тыныш домбыра әуені + sfx жинағының дыбыстары -> mix.wav"""
import sys,os,wave,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','sfx')); import kit
SR=48000;D=14.27;N=int(D*SR);B=7.1/8;rg=np.random.default_rng(3);bus=np.zeros((N+SR*4,2))
f=lambda m:440*2**((m-69)/12)
def put(x,t,g,p=0):
    i=int(t*SR);x=x[:max(0,len(bus)-i)];bus[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2);bus[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)
def dom(m,d=1.8):                       # шертпе ішек (Карплус–Стронг)
    P=SR/f(m)-.5;L=int(P);fr=P-L;n=int(d*SR);b=rg.uniform(-1,1,L);b=np.convolve(np.r_[b,b],np.ones(5)/5,'same')[:L]
    y=np.zeros(n);y[:L]=b-b.mean();dec=.996
    for s in range(L,n,L-1):            # блокпен есептеу: кідіріс L-1 сэмплден кем емес
        e=min(n,s+L-1);k=np.arange(s,e);g=lambda o:np.where(k-o>=0,y[np.maximum(k-o,0)],0)
        a=(1-fr)*g(L)+fr*g(L+1);c=(1-fr)*g(L+1)+fr*np.where(k-L-2>=0,y[np.maximum(k-L-2,0)],0);y[s:e]+=dec*.5*(a+c)
    return y/np.abs(y).max()*np.minimum(1,(d-np.arange(n)/SR)/.2)
def pad(m,d):
    t=np.arange(int(d*SR))/SR;e=np.minimum(1,t/.9)*np.minimum(1,(d-t)/.9)
    return sum(np.sin(2*np.pi*f(m)*(1+q)*t+q*700)+.25*np.sin(4*np.pi*f(m)*(1+q)*t) for q in(-.0025,0,.0025))*e/3
for b,ch in zip((0,4,8,12),([38,57,62,65],[46,58,62,65],[41,57,60,65],[38,57,62,69])):
    for j,m in enumerate(ch): put(pad(m,4*B+.9),max(0,b*B-.3),.10+(.05 if b>=8 else 0),(j-1.5)*.4)
mel=[(0,69),(1,74),(1.5,72),(2,69),(3,67),(4,65),(5,67),(5.5,69),(6,70),(7,69),
     (8,77),(8.75,76),(9,74),(9.5,72),(10,74),(10.5,69),(11,72),(12,74),(12.5,72),(13,69),(13.5,72),(14,74)]
for b,m in mel:
    put(dom(m),b*B+.03,.34,.15);put(dom(62 if m!=70 else 58),b*B+.045,.15,-.2)
for b in range(8,14):
    for k in(.25,.5,.75): put(dom(62,.7),(b+k)*B,.09,-.35)
ir=rg.standard_normal((int(1.8*SR),2))*np.exp(-np.arange(int(1.8*SR))/SR*3.2)[:,None];ir/=np.sqrt((ir**2).sum(0));L=len(bus)+len(ir)
for c in(0,1): bus[:,c]+=.3*np.fft.irfft(np.fft.rfft(bus[:,c],L)*np.fft.rfft(ir[:,c],L),L)[:len(bus)]
m=bus[:N];m=m/np.abs(m).max()*.55
fx=np.zeros(N,np.float32)
EV=[("whoosh-slow-soft",.6,.55),("shimmer-medium-soft",1.1,.5),("whoosh-slow-medium",3.6,.6),("appear-materialise",4.1,.5),
    ("pop-small-in",5.05,.5),("riser-2s-soft",7.1,.55),("boom-drop-medium",7.1,1.5),("shimmer-long-sparkle",7.85,.5),("whoosh-medium-soft",11.45,.5),("shimmer-long-soft",12.4,.5)]
kit.extra(fx,[dict(id=a,t=t,vol=v) for a,t,v in EV],.45)
o=m+fx[:,None];o[:int(.05*SR)]*=np.linspace(0,1,int(.05*SR))[:,None];k=int(1.3*SR);o[-k:]*=(np.linspace(1,0,k)**1.3)[:,None]
o=np.tanh(o*1.15)*.88
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes())
print('peak',np.abs(o).max(),[round(float(np.sqrt((o[i*SR:(i+1)*SR]**2).mean())),3) for i in range(14)])
# домбыра дыбысының биіктігін тексеру
for q in(62,69,77):
    x=dom(q);X=np.abs(np.fft.rfft(x[:SR],SR*4));lo,hi=int(f(q)*4*.94),int(f(q)*4*1.06);print(q,round(f(q),1),(lo+X[lo:hi].argmax())/4)
