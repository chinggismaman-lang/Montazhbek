"""Осы видеоға арналған әуен: нота → FluidR3 GM үлгілері → voice-пен микс. Іске қосу: python3 music.py (репо түбірінен)"""
import mido,random,subprocess,sys,wave
sys.path.insert(0,'sfx')
random.seed(4);WD='.matin/eki-juma-2027/';ev=[];T=lambda s:int(s*960)   # 1 тик = 1/960 с
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':10}                          # B = си-бемоль
def n(x):return N[x[0]]+12*(int(x[1])+1)
def note(ch,p,t,d,v,hum=.008):
    p=n(p) if isinstance(p,str) else p;t=max(0,t+random.uniform(-hum,hum));v=max(1,min(127,int(v+random.uniform(-5,5))))
    ev.append((T(t),1,mido.Message('note_on',channel=ch,note=p,velocity=v)));ev.append((T(t+d),0,mido.Message('note_off',channel=ch,note=p)))
def cc(ch,c,v,t=0):ev.append((T(t),0,mido.Message('control_change',channel=ch,control=c,value=int(v))))
def sw(ch,pts):
    for(a,x),(b,y)in zip(pts,pts[1:]):
        k=max(2,int((b-a)/.06))
        for i in range(k):cc(ch,11,x+(y-x)*i/k,a+(b-a)*i/k)
INS={0:(24,104,52),1:(106,50,64),2:(0,78,74),3:(48,84,64),4:(42,98,50),5:(43,86,64),6:(46,80,84),7:(47,84,64),8:(52,54,64),10:(9,52,80),11:(116,62,58)}
for ch,(p,vol,pan)in INS.items():
    ev.append((0,-1,mido.Message('program_change',channel=ch,program=p)));cc(ch,7,vol);cc(ch,10,pan);cc(ch,91,70 if ch not in(7,11,5)else 40);cc(ch,11,110)
def dom(p,t,d,v,drone=None): # домбыра: нейлон ішек + шертпе, төменгі ішек қоса қағылады
    if drone:note(0,drone,t,d*1.3,v*.62);note(1,drone,t,d,v*.4);t+=.014
    note(0,p,t,d*1.35,v);note(1,p,t,d,v*.62)
# 1. Күнтізбе: жалғыз домбыра
for t,p,d,v,dr in[(.15,'D4',.9,74,'D3'),(.85,'A4',.5,70,0),(1.2,'C5',.4,74,0),(1.55,'A4',.8,70,0),(2.2,'G4',.4,66,0),(2.55,'A4',.5,70,0),(3.08,'D5',1.1,92,'D4')]:dom(p,t,d,v,dr)
# парақтар: үдеген қағыс
S=['D4','A3','D4','F4','D4','G4','F4','A4','G4','A4','C5','A4','D5','C5','D5','F5','D5','F5','G5','F5','A5','G5','A5','C6']
for i,p in enumerate(S):u=(i/len(S))**.72;dom(p,3.95+2.35*u,.16,58+i*1.9,'D4' if i%4==0 else None)
for i in range(22):note(7,'D2',4.6+i*.078,.1,22+i*2.6)
for p in('D4','A4','D5'):dom(p,6.34,1.4,96)
note(7,'D2',6.34,1.5,88);note(5,'D2',6.34,2.4,74);note(2,'D2',6.34,2.4,60)
note(2,'A4',7.07,1,44);note(2,'D5',7.99,.6,46);dom('D5',8.42,1,88,'A4');note(10,'D5',8.42,1,50)
# 2. Планета ашылады; аккордтар
CH={'Dm':('D2',['A3','D4','F4']),'Bb':('B1',['B3','D4','F4']),'F':('F2',['A3','C4','F4']),'C':('C2',['G3','C4','E4']),'Gm':('G2',['B3','D4','G4'])}
def pad(c,t,d,v,arp=0,st=0):
    b,x=CH[c];note(5,b,t,d,v*.9)
    for p in x:note(3,p,t-.05,d+.25,v)
    note(3,n(x[0])-12,t-.05,d+.25,v*.8)
    if arp:
        seq=[n(b)+12]+[n(p) for p in x]+[n(x[1])+12,n(x[2])]
        k=int(round(d/st))
        for i in range(k):note(2,seq[i%len(seq)],t+i*st,st*2.2,arp-(i%4!=0)*9)
for i,p in enumerate(['D4','F4','A4','C5','D5','F5','A5','C6','D6']):note(6,p,8.98+i*.07,1.2,50+i*4)
b=.7;t0=9.02
for c,t,v in[('Dm',t0,70),('Bb',t0+2.8,54),('F',t0+5.6,62),('C',t0+8.4,64)]:pad(c,t,2.8,v,46,.35)
sw(3,[(8.9,50),(9.9,118),(11.5,88),(14.5,82),(15.4,112),(18,92),(20.1,112)])
mel=[('D5',1),('C5',.5),('A4',.5),('A4',1),('G4',.5),('A4',.5),('F4',1),('G4',.5),('A4',.5),('D4',2),('A4',1),('C5',.5),('D5',.5),('C5',1),('A4',1),('G4',1.5),('A4',.5),('G4',1),('C5',1)]
t=t0
for i,(p,d)in enumerate(mel):dom(p,t,d*b,76,'D4' if p in('D5','A4')and d>=1 else None);t+=d*b
for p,a,d in[('A4',11.9,2.6),('C5',14.6,1.4),('D5',16.0,.7),('C5',16.7,.7),('E4',17.4,1.4),('G4',18.8,1.4)]:note(4,p,a,d,58)
for p,a in[('F5',14.6),('A5',14.95),('C6',15.3)]:note(10,p,a,1,44)
# 3. Жыл жолы: жүріс ырғағы, төрт маусым
b=.65;t0=20.2
for i,c in enumerate(['F','C','Dm','Bb','F','C']):pad(c,t0+i*1.3,1.3,66+i*4,52+i*2,b/2)
sw(3,[(20.1,86),(23,96),(27.6,122),(28.4,90)])
m=[('C5',.5),('D5',.5),('F5',.5),('D5',.5),('C5',.5),('G4',.5),('A4',.5),('C5',.5),('D5',.5),('F5',.5),('G5',.5),('F5',.5),('D5',.5),('C5',.5),('D5',1),('F5',.5),('G5',.5),('A5',.5),('G5',.5),('G5',.5),('E5',.5),('G5',1)]
t=t0
for i,(p,d)in enumerate(m):dom(p,t,d*b,80+i*.9,n(p)-5 if i%2==0 else None);t+=d*b
for k in range(12):
    note(11,45 if k%2==0 else 52,t0+k*b,.3,(60 if k%4==0 else 44)+k)
    if k%2:note(11,57,t0+k*b+b/2,.2,30+k)
    note(7,'F2' if k%4<2 else 'C2',t0+k*b,.3,24+k*2) if k%2==0 else None
for p,a,d in[('A4',22.8,1.3),('B4',24.1,1.3),('C5',25.4,1.3),('E5',26.7,1.2)]:note(4,p,a,d,62)
# 4. Соңғы жұма: қобыз үні
for c,t,d,v in[('Bb',28.02,1.33,62),('Gm',29.35,1.3,58),('C',30.65,.85,62),('F',31.5,1.8,72)]:pad(c,t,d,v,44,d/4)
for p,a,d,v in[('D5',28.05,.9,78),('F5',28.95,.45,76),('D5',29.4,.85,74),('B4',30.2,.45,70),('C5',30.65,.45,76),('E5',31.07,.43,80),('F5',31.5,1.75,86)]:note(4,p,a,d+.08,v)
sw(4,[(28,84),(28.6,112),(29.4,92),(31.4,112),(31.9,122),(33.2,80)])
dom('C5',32.1,.5,64);dom('A4',32.5,.7,62)
# 5. Тілек
for c,t,d,v in[('Bb',33.3,.92,70),('C',34.2,.92,76),('F',35.1,2.5,84)]:
    pad(c,t,d,v,50,.23 if d<1 else .28)
    for p in CH[c][1]:note(8,n(p)+12,t,d+.2,56)
for p,a,d in[('D5',33.3,.45),('F5',33.75,.45),('G5',34.2,.45),('E5',34.65,.45),('F5',35.1,2.2)]:dom(p,a,d,82,n(p)-5)
for p,a in[('A4',35.1),('C5',35.38),('F5',35.66),('A5',35.94),('C6',36.3),('F6',36.7)]:note(10,p,a,1.6,46);note(6,p,a,1.8,54)
note(7,'F2',35.1,2,64);sw(3,[(33.2,90),(35.1,120),(36.3,104),(37.7,20)]);sw(8,[(33.2,60),(35.3,110),(37.7,10)])
ev.sort(key=lambda e:(e[0],e[1]));mf=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000));last=0
for a,_,msg in ev:tr.append(msg.copy(time=a-last));last=a
mf.save(WD+'music.mid')
subprocess.run(['fluidsynth','-ni','-q','-g','.5','-r','48000','-o','synth.reverb.room-size=0.82','-o','synth.reverb.level=0.75','-o','synth.reverb.damp=0.35','-o','synth.chorus.active=0','-F',WD+'music_raw.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',WD+'music.mid'],check=True)
# дыбыстар
import numpy as np
from kit import extra
E=[{"id":"writing-pen-draw","t":3.05,"vol":.7},{"id":"writing-pen-draw","t":8.35,"vol":.6}]
for i in range(0,26,2):E.append({"id":["foley-paper-touch","props-page-turn","foley-paper-slide"][i//2%3],"t":3.95+2.3*(i/26)**.72,"vol":.55+.02*i})
E+=[{"id":"impact-deep-soft","t":6.32,"vol":.5},{"id":"whoosh-slow-soft","t":9.35,"vol":.7},{"id":"shimmer-medium-soft","t":14.75,"vol":.4},{"id":"foley-paper-slide","t":18.3,"vol":1.1},{"id":"whoosh-medium-soft","t":18.45,"vol":.5},{"id":"whoosh-medium-soft","t":20.05,"vol":.4},{"id":"whoosh-slow-soft","t":24.6,"vol":.35},{"id":"whoosh-slow-soft","t":25.9,"vol":.35},{"id":"whoosh-slow-soft","t":27.5,"vol":.4},{"id":"whoosh-slow-soft","t":33.9,"vol":.45},{"id":"shimmer-long-soft","t":35.1,"vol":.4}]
o=np.zeros(48000*39,np.float32);extra(o,E,.3)
w=wave.open(WD+'sfx2.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(o,-.95,.95)*32767).astype('<i2').tobytes());w.close()
# микс: дауыс сөйлегенде музыка сәл шегінеді
f=("[0:a]loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,asplit[v][k];[1:a]atrim=0:37.97,highpass=f=45,equalizer=f=2600:t=q:w=1.1:g=-2.5,volume=%sdB[m];"
   "[m][k]sidechaincompress=threshold=0.03:ratio=2.6:attack=60:release=420[d];[2:a]volume=0.8[s];[v][d][s]amix=3:normalize=0:duration=longest,atrim=0:37.97,volume=2.6dB,alimiter=limit=0.84:level=0,afade=t=out:st=37.5:d=0.47[a]")
import re
l=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',WD+'music_raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
subprocess.run(['ffmpeg','-v','error','-y','-i',WD+'voice.wav','-i',WD+'music_raw.wav','-i',WD+'sfx2.wav','-filter_complex',f%round(-22.5-l,1),'-map','[a]','-ar','48000','-ac','2',WD+'mix.wav'],check=True)
print('музыка LUFS',l)
