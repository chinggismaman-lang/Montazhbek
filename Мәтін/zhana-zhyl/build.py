"""Жаңа жыл мультигі: python3 Мәтін/zhana-zhyl/build.py time|board|cover"""
import json,os,subprocess,sys,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); WD='.matin/zhana-zhyl'; FPS=30
SR=48000; DUR=34.0
T0=[0,4.6,10.4,16.0,21.8,27.6]; VO=[1.5,5.5,11.2,16.8,22.6,28.2]   # сахна және дауыс басталуы
def times():
    P=json.load(open('Мәтін/zhana-zhyl.json')); tl=json.load(open(WD+'/timeline.json'))['scenes']
    v=np.zeros(int(DUR*SR),np.float32); sc=[]
    for i,(p,s) in enumerate(zip(P['scenes'],tl)):
        raw=subprocess.run(['ffmpeg','-v','error','-i',f'{WD}/scene{i:02d}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
        x=np.frombuffer(raw,np.float32); k=int(VO[i]*SR); v[k:k+len(x)]+=x
        w=[dict(q,s=round(q['s']-s['s']+VO[i],3),e=round(q['e']-s['s']+VO[i],3)) for q in s['words']]
        for q in w:  # Whisper қателескен екі сөз, тыңдап өлшенген уақыты
            fix={'дастарқаныңызға':(24.28,25.12),'береке':(25.18,25.55),'тілейміз.':(25.57,26.08)}.get(q['w'])
            if fix: q['s'],q['e']=fix
        ch=[[]]
        for q in w:
            if ch[-1] and (len(' '.join(a['w'] for a in ch[-1]+[q]))>19): ch.append([])
            ch[-1].append(q)
        # соңында жалғыз сөз қалмасын
        if len(ch)>1 and len(ch[-1])==1 and len(ch[-2])>2: ch[-1].insert(0,ch[-2].pop())
        end=T0[i+1] if i+1<len(T0) else DUR+1
        print(p['art'],T0[i],end,'дауыс',w[0]['s'],w[-1]['e'],[' '.join(q['w'] for q in c) for c in ch]); assert w[-1]['e']<end
        sc.append(dict(art=p['art'],t0=T0[i],t1=end,words=w,chunks=ch))
    h=SR//FPS; r=np.sqrt((v[:len(v)//h*h].reshape(-1,h)**2).mean(1)); r=np.clip(r/(np.percentile(r[r>.01],90)),0,1)
    json.dump(dict(fps=FPS,dur=DUR,env=[round(float(a),3) for a in r],scenes=sc),open(WD+'/data.json','w'),ensure_ascii=False)
    with wave.open(WD+'/vo.wav','wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((np.clip(v,-1,1)*32767).astype('<i2').tobytes())
def shots(ts,out): subprocess.run(['node',HERE+'/shot.js',WD+'/data.json',','.join(map(str,ts)),out],check=True)
def board():
    d=WD+'/rf'; os.makedirs(d,exist_ok=True); ts=[2.6,7.6,14.2,18.2,25.2,29.0,31.6,'cover']; shots(ts,d)
    lab=['1. Сәлемдесу','2. Ауылға Жаңа жыл келді','3. Шырша жанады','4. Балалар қуанышы','5. Отбасы, дастарқан','6. Құттықтау','6. Соңғы кадр','Обложка']
    B=Image.new('RGB',(4*560+20,2*1050+20),'#1b1f33'); g=ImageDraw.Draw(B); f=ImageFont.truetype('.claude/skills/matin-video/fonts/Rubik.ttf',34)
    for i,l in enumerate(lab):
        x,y=20+i%4*560,20+i//4*1050; B.paste(Image.open(f'{d}/{i:02d}.jpg').resize((540,960),Image.LANCZOS),(x,y+55)); g.text((x,y+4),l,font=f,fill='#FFCF5A')
    B.save('Раскадровка/zhana-zhyl_раскадровка.jpg',quality=90)
if __name__=='__main__':
    if sys.argv[1] in('time','board'): times()
    if sys.argv[1]=='board': board()
