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
fc=f"[0]atrim=0:{g},atempo={SP}[a];[0]atrim={g},asetpts=PTS-STARTPTS,atempo={SP},adelay={int(GAP[1]*1000)}:all=1[b];[a][b]concat=n=2:v=0:a=1,adelay={int(HEAD*1000)}:all=1,apad,atrim=0:{dur},loudnorm=I=-15:TP=-1.5:LRA=7,aresample=48000[o]"
subprocess.run(["ffmpeg","-v","error","-y","-i",H+"/dauys.mp3","-filter_complex",fc,"-map","[o]","-ac","1",W+"/voice.wav"],check=True)
print(dur); s=-1
for o in out:
    if o['seg']!=s: s=o['seg'];print()
    print(f"{o['w']}@{o['s']:.2f}",end=' ')
