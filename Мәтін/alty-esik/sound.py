# Дыбыс жолы: python3 sound.py <шығатын.wav>
import json,os,subprocess,sys,numpy as np
from scipy.signal import lfilter,butter
D=os.path.dirname(os.path.abspath(__file__));R=D+'/../..';SR=48000;END=81.4;N=int(END*SR);rng=np.random.default_rng(3)
def load(f):
    b=subprocess.check_output(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-']);return np.frombuffer(b,np.float32).astype(float)
T=lambda d:np.arange(int(d*SR))/SR
meta={s['id']:s for s in json.load(open(R+'/sfx/sounds.json'))['sounds']}
fx=np.zeros(N);log=[]
def put(x,t,v):
    i=max(0,int(t*SR));x=x[:N-i];fx[i:i+len(x)]+=x*v/max(1e-6,np.abs(x).max())
def s(i,t,v=.3):put(load(f"{R}/sfx/{meta[i]['file']}"),t,v)
def reson(x,f,bw):
    r=np.exp(-np.pi*bw/SR);return lfilter([1-r],[1,-2*r*np.cos(2*np.pi*f/SR),r*r],x)
def baa(d=.85,f=300):
    t=T(d);trem=np.sin(2*np.pi*8.5*t);f0=f*(1+.05*trem)*(1.06-.16*t/d);ph=np.cumsum(f0)/SR
    src=2*(ph%1)-1+.12*rng.normal(size=len(t));o=np.clip((t-.07)/.08,0,1)
    y=(1-o)*reson(src,320,90)*.6+o*(reson(src,820,110)+.7*reson(src,1500,150)+.35*reson(src,2700,220))
    return y*(.62+.38*trem)*np.minimum(1,t/.04)*np.minimum(1,(d-t)/.15)
def horn(d):
    t=T(d);return np.tanh(2*(np.sin(2*np.pi*415*t)+np.sin(2*np.pi*523*t)))*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.03)
def bell(d=3):
    t=T(d);return sum(a*np.sin(2*np.pi*220*k*t)*np.exp(-t*q) for k,a,q in[(1,.7,1),(2,1,1.4),(2.4,.6,1.8),(3,.5,2.4),(4.2,.35,3.5),(5.4,.2,5)])
def wind(d):
    t=T(d);b,a=butter(2,[250/(SR/2),900/(SR/2)],'band');return lfilter(b,a,rng.normal(size=len(t)))*(.6+.4*np.sin(2*np.pi*.4*t))*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.5)
def chirp(t0):
    for k in range(3):
        t=T(.09);put(np.sin(2*np.pi*(3200*t+9000*t*t*(1 if k%2 else -1)))*np.sin(np.pi*t/.09),t0+k*.13,.07)
for t in(.15,1.35,2.75):s('props-drip',t,.32)
s('whoosh-fast-soft',4.25,.2);s('foley-card-touch',4.5,.3);s('celebration-popper',5.6,.28);s('celebration-applause-small',5.7,.16)
s('swish-soft',7.95,.18);s('notification-failure-pluck',8.55,.18);s('shimmer-medium-soft',10.3,.16);s('foley-paper-slide',12.5,.25);s('mechanical-latch-heavy',13.15,.35)
s('whoosh-medium-medium',13.85,.25);s('props-doorbell',14.0,.14)
for t in(15.25,15.5,15.75,15.98):s('notification-message-in-soft',t,.2)
put(baa(),17.5,.3);s('notification-failure-deflate',18.72,.2);s('foley-fabric-slide',19.9,.25)
for k in range(8):s('impact-light-soft',20.97+k*.14,.22)
s('whoosh-medium-medium',21.9,.25);s('keyboard-typing-steady-medium',22.15,.12);s('pop-medium-bubble',23.75,.25);s('foley-fabric-slide',24.95,.22);s('time-stopwatch',26.5,.09)
s('cinematic-slam-big',30.04,.5);s('foley-wood-slide',32.05,.3);s('shimmer-medium-sparkle',32.3,.15)
for t in(33.9,34.85,35.75):s('whoosh-fast-medium',t,.22);s('foley-fabric-touch',t+.35,.2)
s('digital-glitch-subtle',37.25,.12);s('mechanical-latch-light',38.45,.3);s('notification-message-in-clear',39.25,.28)
s('whoosh-medium-soft',40.15,.2);put(horn(.16),42.12,.13);put(horn(.3),42.33,.13);put(baa(.6,320),43.3,.17)
s('whoosh-medium-soft',44.1,.18)
put(wind(3.6),53.9,.12)
for k in range(4):s('foley-fabric-touch',54.2+k*.36,.12)
s('time-clock-fast',58.0,.16)
for i in range(6):s('mechanical-latch-heavy',59.08+i*.24,.24);s('tone-step-%d'%min(i+1,5),59.12+i*.24,.13)
s('props-doorbell',60.9,.13);s('impact-light-soft',62.95,.3)
put(bell(),65.35,.26);put(bell(),66.6,.2);put(bell(),67.85,.13)
s('celebration-fireworks',65.5,.22);s('phone-ring-modern',66.95,.1);s('foley-fabric-slide',68.9,.28)
s('foley-glass-touch',70.4,.16);s('props-drip',71.75,.26);s('celebration-confetti',73.05,.2);s('shimmer-long-soft',75.0,.14);chirp(75.6);chirp(76.8)
for i in range(3):s('pop-large-bubble',77.2+i*.22,.32)
s('props-drip',78.95,.32);s('props-drip',80.25,.34);chirp(79.7)
v=load(D+'/dauys.mp3');c=int(48.36*SR);f=int(.02*SR);a,b=v[:c].copy(),v[c:].copy();a[-f:]*=np.linspace(1,0,f);b[:f]*=np.linspace(0,1,f)
v=np.concatenate([a,np.zeros(int(1.63*SR)),b]);v=np.pad(v,(0,max(0,N-len(v))))[:N]
r=np.sqrt(np.mean(v[np.abs(v)>.01]**2));v*=.17/r;v=np.tanh(v*1.1)/1.1
e=np.abs(v);k=int(.25*SR);env=np.convolve(e,np.ones(k)/k,'same');duck=1-.45*np.clip(env/.06,0,1)
m=np.zeros(N)
def mus(f,t0,t1,vol,fi,fo):
    x=load(R+'/music/'+f);n=int((t1-t0)*SR);x=x[:n]*vol;t=np.arange(len(x))/SR;x=x*np.minimum(1,t/fi)*np.minimum(1,np.maximum(0,(t1-t0-t)/fo));i=int(t0*SR);m[i:i+len(x)]+=x[:N-i]
mus('балалар/silly-boy.mp3',.0,48.28,.26,.3,.03);mus('әсерлі/lovely-piano-song.mp3',62.0,END,.34,1.2,1.6)
y=v+m*duck+fx;pk=np.abs(y).max();print('шың',pk)
y.astype(np.float32).tofile(sys.argv[1]+'.raw')
subprocess.check_call(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i',sys.argv[1]+'.raw','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar',str(SR),'-ac','2',sys.argv[1]])
