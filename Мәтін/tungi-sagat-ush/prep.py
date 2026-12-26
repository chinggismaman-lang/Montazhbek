"""Дауыс: 1.1x жылдамдату + пауза, мәтін сөздерін дауысқа туралау -> words.json"""
import json,subprocess,sys,os,re
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[1]; heard=json.load(open(sys.argv[2]))
SP=1.1
TEXT="""Түнгі сағат үш. Бүкіл әлем ұйықтап жатыр. | Ал дәл осы сәтте сенің миыңда өміріңді түбегейлі өзгертетін төтенше жиналыс басталады. | Кенет өзіңді әлемдегі ең тәртіпті адам сезінесің. | Ертең таңғы алтыда тұрасың! Он шақырым жүгіресің! | Ағылшын тілін бір айда меңгеріп, өз бизнесіңді ашасың! | Миыңның ішінде кішкентай менеджерлер жүгіріп, тақтаға сызба сызып, мотивациялық музыканы барынша қатты қосып қойған. | Тіпті қандай кроссовка киетініңе дейін шешіп тастадың. | Сен сондай шабытпен оятқышты сағат алтыға қоясың да, көзіңді жұмасың. | Ұйқыға үш сағатқа да жетпейтін уақыт қалды, бірақ рухың мықты! | Және келесі секундта таңғы алты. | Оятқыш шырылдайды. | Түндегі миллиардер мен спортшы ізім-ғайым жоқ. | Орнында тек көрпеге оранған, өмірге өкпелі бір түйір жәндік жатыр. | Сол кезде миыңдағы бастық келіп, дабылды өшіреді де, сабырмен былай дейді: | «Ертең дүйсенбі емес қой, нағыз өмірді келесі аптадан бастайық». | Ал түн ортасы келгенде бәрі қайта басталады. | Осы видеоны дәл қазір түнгі жоспар құрып жатқан досыңа жібер."""
SEG=[(0.05,2.91),(3.35,9.26),(9.61,12.73),(13.14,16.04),(16.35,19.65),(19.88,27.29),(27.62,31.0),(31.1,36.34),(36.74,40.97),(41.41,44.15),(44.58,45.75),(46.08,48.95),(49.2,54.44),(54.79,59.98),(60.57,64.68),(65.09,68.51),(69.21,72.72)]
GAP=(44.35,0.55)      # "таңғы алты" соңынан кейін оятқышқа орын
HEAD=0.25; TAIL=0.7
n=lambda s:re.sub(r'[^\w]','',s.lower())
def m(t): return HEAD+(t+0)/SP+(GAP[1] if t>GAP[0] else 0)
out=[]
for i,(seg,(a,b)) in enumerate(zip(TEXT.split('|'),SEG)):
    ws=seg.split(); true=''.join(n(w) for w in ws)
    hc=[];ht=[]
    for w,s,e in heard:
        if a-.25<=(s+e)/2<=b+.25:
            c=n(w)
            for k,ch in enumerate(c): hc.append(ch); ht.append(s+(e-s)*k/len(c))
    A,B=len(true),len(hc); D=np.zeros((A+1,B+1)); D[:,0]=range(A+1); D[0]=range(B+1)
    for x in range(1,A+1):
        for y in range(1,B+1):
            D[x,y]=min(D[x-1,y-1]+(true[x-1]!=hc[y-1]),D[x-1,y]+1,D[x,y-1]+1)
    x,y=A,B; mp=[None]*A
    while x and y:
        if D[x,y]==D[x-1,y-1]+(true[x-1]!=hc[y-1]): mp[x-1]=ht[y-1];x-=1;y-=1
        elif D[x,y]==D[x-1,y]+1: x-=1
        else: y-=1
    idx=[k for k in range(A) if mp[k] is not None]
    tt=np.interp(range(A),idx,[mp[k] for k in idx]); p=0; st=[]
    for w in ws: st.append(max(a,min(b-.1,tt[p]))); p+=len(n(w))
    st[0]=a
    for k,w in enumerate(ws):
        e=st[k+1] if k+1<len(ws) else b
        out.append(dict(w=w,s=round(m(st[k]),3),e=round(m(e),3),seg=i))
dur=round(m(72.8)+TAIL,3)
json.dump(dict(dur=dur,words=out),open(H+'/words.json','w'),ensure_ascii=False)
g=GAP[0]
import wave
def pcm(a): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",H+"/dauys.mp3","-af",a,"-ac","1","-ar","48000","-f","f32le","-"],stdout=-1,check=True).stdout,np.float32)
y=pcm(f"apad=pad_dur=1,atempo={SP},loudnorm=I=-15:TP=-1.5:LRA=7"); k=int(g/SP*48000); z=lambda q:np.zeros(int(q*48000),np.float32)
y=np.concatenate([z(HEAD),y[:k],z(GAP[1]),y[k:],z(2)])[:int(dur*48000)]
# туралықты тексеру: түпнұсқа қарқындылығымен салыстыру
o=pcm("anull"); en=lambda x,t:np.sqrt(np.mean(x[max(0,int(t*48000)):int(t*48000)+2400]**2)+1e-9)
for c in (5,20,35,50,65):
    ts=np.arange(c,c+6,.02); A=np.log([en(o,t) for t in ts]); L=np.arange(-.5,.5,.02)
    r=[np.corrcoef(A,np.log([en(y,m(t)+l) for t in ts]))[0,1] for l in L]; print("ығысу",c,round(float(L[int(np.argmax(r))]),2),round(max(r),3))
with wave.open(W+"/voice.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes())
print(dur); s=-1
for o in out:
    if o['seg']!=s: s=o['seg'];print()
    print(f"{o['w']}@{o['s']:.2f}",end=' ')
