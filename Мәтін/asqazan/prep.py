"""Дауыс + паузалар, сөздерді туралау -> words.json, voice.wav"""
import json,subprocess,sys,os,re,wave
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[1]; heard=json.load(open(sys.argv[2]))
TEXT="""Сенің ішіңде нағыз химиялық зертхана бар екенін білесің бе? | Ондағы сұйықтық тіпті темірді де зақымдай алатындай өте күшті! | Бұл сенің асқазаныңдағы тұз қышқылы. | Ол күн сайын сен жеген алманы, нанды, | тіпті зиянды микробтарды да лезде ерітіп жібереді. | Бірақ бір қызық сұрақ бар. | Егер қышқыл сондай азулы болса, ол асқазанның өз қабырғасын неге тесіп тастамайды? | Себебі асқазанның ішінде көзге көрінбейтін ерекше қорғаныс шебі бар. | Қабырғадағы арнайы жасушалар тоқтаусыз қалың, тайғанақ шырышты қабат жасап шығарады. | Бұл қабат нағыз сауыт сияқты. | Қышқыл тамшылары қабырғаға шабуылдаған сайын, әлгі сауыттан тайып кетіп, ішке қарай кері домалайды. | Ол аз болса, асқазанның ішкі жасушалары әр үш-бес күн сайын су жаңасына ауысып отырады. | Яғни сенің асқазаның өзін үнемі жөндеп үлгереді! | Денеміз дәл осындай ақылды механизм. | Келесі жолы тамақ ішкенде, | ішіңдегі кішкентай қорғаушыларға рақмет айтуды ұмытпа!"""
SEG=[(0,3.32),(3.7,7.54),(7.92,10.34),(10.58,13.22),(13.58,16.18),(16.6,17.74),(17.8,23.04),(23.42,27.94),(28.14,33.14),(33.5,35.3),(35.36,41.24),(41.56,46.68),(47.08,50.72),(50.84,53.12),(53.36,54.86),(55.04,57.98)]
def pcm(a): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",H+"/dauys.mp3","-af",a,"-ac","1","-ar","48000","-f","f32le","-"],stdout=-1,check=True).stdout,np.float32)
y=pcm("loudnorm=I=-15:TP=-1.5:LRA=7")
def quiet(a,b):
    ts=np.arange(a,b,.01); e=[np.sqrt(np.mean(y[int((t-.03)*48000):int((t+.03)*48000)]**2)) for t in ts]; k=int(np.argmin(e)); print("үзіліс",round(ts[k],2),"rms %.4f"%e[k]); return float(ts[k])
HEAD=.35; TAIL=1.5
CUT=[(quiet(23.0,23.5),.75),(quiet(50.45,50.8),.6)]
m=lambda t:HEAD+t+sum(g for c,g in CUT if t>c)
n=lambda s:re.sub(r'[^\w]','',s.lower()); out=[]
for i,(seg,(a,b)) in enumerate(zip(TEXT.split('|'),SEG)):
    ws=seg.split(); true=''.join(n(w) for w in ws); hc=[];ht=[]
    for w,s,e in heard:
        if a-.15<=(s+e)/2<=b+.15:
            c=n(w)
            for k,ch in enumerate(c): hc.append(ch); ht.append(s+(e-s)*k/len(c))
    A,B=len(true),len(hc); D=np.zeros((A+1,B+1)); D[:,0]=range(A+1); D[0]=range(B+1)
    for x in range(1,A+1):
        for z in range(1,B+1): D[x,z]=min(D[x-1,z-1]+(true[x-1]!=hc[z-1]),D[x-1,z]+1,D[x,z-1]+1)
    x,z=A,B; mp=[None]*A
    while x and z:
        if D[x,z]==D[x-1,z-1]+(true[x-1]!=hc[z-1]): mp[x-1]=ht[z-1];x-=1;z-=1
        elif D[x,z]==D[x-1,z]+1: x-=1
        else: z-=1
    idx=[k for k in range(A) if mp[k] is not None]; tt=np.interp(range(A),idx,[mp[k] for k in idx]); p=0; st=[]
    for w in ws: st.append(max(a,min(b-.1,tt[p]))); p+=len(n(w))
    st[0]=a
    for k,w in enumerate(ws): out.append(dict(w=w,s=round(m(st[k]),3),e=round(m(st[k+1] if k+1<len(ws) else b),3),seg=i))
Z=lambda q:np.zeros(int(q*48000),np.float32); parts=[Z(HEAD)]; p=0
for c,g in CUT: parts+=[y[p:int(c*48000)],Z(g)]; p=int(c*48000)
parts.append(y[p:]); v=np.concatenate(parts); dur=round(m(58.0)+TAIL,3); v=np.concatenate([v,Z(3)])[:int(dur*48000)]
json.dump(dict(dur=dur,words=out),open(H+'/words.json','w'),ensure_ascii=False)
with wave.open(W+"/voice.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(v,-1,1)*32767).astype(np.int16).tobytes())
print(dur); s=-1
for o in out:
    if o['seg']!=s: s=o['seg'];print()
    print(f"{o['w']}@{o['s']:.2f}",end=' ')
