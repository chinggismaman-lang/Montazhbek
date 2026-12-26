"""Дауыс + паузалар, сөздерді туралау -> words.json, voice.wav"""
import json,subprocess,sys,os,re,wave
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[1]; heard=json.load(open(sys.argv[2]))
TEXT="""Қызықсыз фильмнің жартысын көріп қойғаның үшін ғана, қалған бір сағатын да қиналып аяқтайсың. | Өмірдегі ең ауыр қателіктер дәл осылай жасалады. | Психологияда бұл «шығынға бату қателігі» деп аталады. | Бір іске уақыт пен ақша салған сайын, | одан бас тарту қиындай түседі. | Миың «еңбегім зая кетпесін» деп дабыл қағады. | Сол үшін ұнамайтын жұмыста жылдап отырасың, | пайдасыз жобаны сүйрейсің, біткен қарым-қатынасты созасың. | Бірақ ащы шындық мынау: | кеше кеткен уақытты ешқандай шешім қайтара алмайды. | Ол кетті. | Ал ертеңгі уақытың әлі өз қолыңда. | Ескі қатені ақтаймын деп, бүгінгі күшіңді тағы сол шұңқырға тастау — | шығынды жаппайды, тек еселейді. | Тұзақтан шығу үшін өзіңе бір сұрақ қой: | «Бұл істі бүгін нөлден бастар ма едім?» | Жауап «жоқ» болса — | дәл қазір тоқта. | Уақытында тоқтау — жеңіліс емес, ертеңіңді құтқару. | Осы ережені ұмытпау үшін видеоны сақтап ал."""
SEG=[(0,5.32),(5.6,8.42),(8.8,11.77),(12.15,14.16),(14.3,15.96),(16.25,18.94),(18.98,21.74),(21.9,25.4),(25.81,27.33),(28.15,30.84),(31.24,32.03),(32.34,34.74),(35.1,38.98),(39.05,41.15),(41.44,43.86),(44.45,46.48),(47.07,48.27),(48.52,49.48),(49.75,53.1),(53.35,56.0)]
def pcm(a): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",H+"/dauys.mp3","-af",a,"-ac","1","-ar","48000","-f","f32le","-"],stdout=-1,check=True).stdout,np.float32)
y=pcm("loudnorm=I=-15:TP=-1.5:LRA=7,aresample=48000")
def quiet(a,b):
    ts=np.arange(a,b,.01); e=[np.sqrt(np.mean(y[int((t-.03)*48000):int((t+.03)*48000)]**2)) for t in ts]; k=int(np.argmin(e)); print("үзіліс",round(ts[k],2),"rms %.4f"%e[k]); return float(ts[k])
HEAD=.3; TAIL=1.7
CUT=[(quiet(27.4,28.1),.35),(quiet(32.05,32.3),.4),(quiet(43.9,44.4),.2),(quiet(46.5,47.0),.5)]
m=lambda t:HEAD+t+sum(g for c,g in CUT if t>c)
n=lambda s:re.sub(r'[^\w]','',s.lower()); out=[]
for i,(seg,(a,b)) in enumerate(zip(TEXT.split('|'),SEG)):
    ws=[]
    for w in seg.split():
        if w=='—': ws[-1]+=' —'
        else: ws.append(w)
    true=''.join(n(w) for w in ws); hc=[];ht=[]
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
parts.append(y[p:]); v=np.concatenate(parts); dur=round(m(56.0)+TAIL,3); v=np.concatenate([v,Z(3)])[:int(dur*48000)]
json.dump(dict(dur=dur,words=out),open(H+'/words.json','w'),ensure_ascii=False)
with wave.open(W+"/voice.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(v,-1,1)*32767).astype(np.int16).tobytes())
print(dur); s=-1
for o in out:
    if o['seg']!=s: s=o['seg'];print()
    print(f"{o['w']}@{o['s']:.2f}",end=' ')
