"""Дауыс + 3 бөлімді музыка (дауыс кезінде жұмсарады, үзілісте көтеріледі) + дыбыс эффектілері → dybys.wav"""
import json,subprocess,sys,os,numpy as np,wave
R=os.path.abspath('../..');sys.path.insert(0,R+'/sfx');import kit
SR=48000;D=114.6;N=int(D*SR);c=json.load(open('cues.json'))
def load(p,af=None,ch=1):
    a=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac',str(ch),'-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(a,capture_output=True,check=True).stdout,'f4').reshape(-1,ch)
rms=lambda x:np.sqrt((x[np.abs(x).max(1)>.01]**2).mean())
v=np.zeros((N,1),'f4');x=load('dauys.mp3','highpass=f=70,acompressor=threshold=-24dB:ratio=2.5:attack=8:release=120');v[:len(x)]=x[:N];v*=.13/rms(v)
# бөлімдер: файл, файл ішіндегі басы, видеодағы басы, соңы, күші
M=[('салтанатты/heroic-adventure',0,0,c['nom'][0]['T'],1.0),('көңілді/happy-whistling-ukulele',16,c['nom'][0]['T'],c['FT'],.95),('әсерлі/shining-stars',80,c['FT'],D,1.0)]
mu=np.zeros((N,2),'f4')
for f,off,a,b,k in M:
    x=load(f'{R}/music/{f}.mp3',ch=2)[int(off*SR):];L=int((b-a+.35)*SR);need=x[:L]
    if len(need)<L: need=np.pad(need,((0,L-len(need)),(0,0)))
    need=need*(.13/rms(need))*k;e=np.ones(L);fi,fo=int(.05*SR),int(.4*SR);e[:fi]=np.linspace(0,1,fi);e[-fo:]=np.linspace(1,0,fo)
    i=int(a*SR);m=min(L,N-i);mu[i:i+m]+=(need*e[:,None])[:m]
fo=int(1.6*SR);mu[-fo:]*=np.linspace(1,0,fo)[:,None]
# дакинг
h=480;p=np.array([np.abs(v[i:i+h]).max() for i in range(0,N,h)]);on=np.convolve((p>.02).astype(float),np.ones(22)/22,'same')>.08
g=np.empty(len(on));y=.75
for i,o in enumerate(on):
    tg=.2 if o else .75;y+=(tg-y)*(.22 if tg<y else .05);g[i]=y
mu*=np.interp(np.arange(N),np.arange(len(g))*h,g)[:,None]
fx=np.zeros(N,'f4');E=[]
A=lambda i,t,vol:E.append(dict(id=i,t=round(t,2),vol=vol))
for t,i in((.05,'pop-large-bubble'),(.95,'pop-medium-bubble'),(1.95,'pop-large-bubble'),(2.75,'pop-medium-bubble'),(3.85,'notification-message-in-soft'),(4.95,'pop-medium-bubble')):A(i,t,.4)
A('riser-1s-strong',7.9,.6);A('cinematic-drum-big',8.0,.9);A('celebration-popper',8.7,.6)
for k,n in enumerate(c['nom']):
    A('whoosh-medium-hard',n['T'],.6);A('impact-deep-firm',n['hit']+.05,.8);A('celebration-popper' if k%3==0 else 'shimmer-short-sparkle' if k%3==1 else 'notification-success-flourish',n['hit']+.1,.45)
n=c['nom'];b=lambda i,j:n[i]['b'][j]
A('time-clock-fast',b(3,0)+.7,.3);A('money-coins-pour',b(4,0)+.5,.4);A('notification-failure-wobble',n[5]['hit']+.45,.45);A('pop-large-out',n[6]['T']+.75,.6)
for t in(n[7]['T']+.5,b(7,0)+.9,b(7,1)+.3):A('mechanical-shutter-heavy',t,.6)
A('notification-success-fanfare',b(8,0)+.8,.4);A('shimmer-medium-soft',b(9,1),.45)
for q in range(4):A('pop-small-bubble',b(10,0)+.6+q*.3,.4)
A('pop-medium-in',b(11,1)+1.6,.5)
fw=c['fw'];A('whoosh-slow-soft',c['FT'],.6);A('shimmer-long-soft',fw[1]+.9,.35);A('celebration-fireworks',fw[3]+.3,.35);A('celebration-popper',fw[5]+1.5,.45);A('cinematic-drum-big',fw[6],.7);A('celebration-fireworks',fw[6]+.5,.6);A('celebration-applause-big',c['END']-.2,.4);A('whoosh-medium-hard',c['END'],.6);A('impact-deep-firm',c['END']+.5,.6)
kit.extra(fx,E,.42)
o=v+mu+fx[:,None]
wave_=(np.clip(o*.8,-1,1)*32767).astype('<i2')
with wave.open('raw.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(wave_.tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000','dybys.wav'],check=True);os.remove('raw.wav')
db=lambda a:20*np.log10(a+1e-9);s=on.repeat(h)[:N];print('дауыс/музыка айырмасы сөйлегенде %.1f дБ'%(db(rms(v))-db(np.sqrt((mu[s]**2).mean()))))
