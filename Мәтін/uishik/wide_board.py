# YouTube раскадровкасы: python3 wide_board.py EP  (уақыт — толық фильмдегі уақыт)
import subprocess,json,tempfile,os,sys,re
from PIL import Image,ImageDraw,ImageFont
exec(re.search(r"^ALL=.*?(?=^B=ALL)",open('board.py').read(),re.S|re.M).group());E=int(sys.argv[1])
j={e:json.loads(subprocess.check_output(['node','wide_render.js','shots'],env={**os.environ,'EP':str(e)})) for e in range(1,E+1)}
off=sum(j[e]['intro']+j[e]['cut'] for e in range(1,E))+j[E]['intro'];last=j[E]['s'][-1]
B=[(-1,"Тарау басы" if E>1 else "Фильмнің аты")]+[x for g in ALL[str(E)] for x in g if 0<=x[0]<last]+([(last+8,"Соңғы сұрақ, жазылу орны"),(-99,"YouTube обложкасы")] if E==5 else [])
B=[(1.8,"Бейсенбі, аялдама") if E==3 and t==1.8 else (t,s) for t,s in B];d=tempfile.mkdtemp()
subprocess.run(['node','wide_render.js','frames',','.join(str(t) for t,_ in B),d],check=True,env={**os.environ,'EP':str(E)})
f=ImageFont.truetype("../../.claude/skills/matin-video/fonts/Rubik.ttf",26);w,h,C=560,315,3;im=Image.new('RGB',(C*(w+14)+14,-(-len(B)//C)*(h+52)+14),'#241c1a');dr=ImageDraw.Draw(im)
for i,(t,s) in enumerate(B):
    x=14+i%C*(w+14);y=14+i//C*(h+52);im.paste(Image.open(f'{d}/f{i:02d}.jpg').resize((w,h),Image.LANCZOS),(x,y));T=int(t+off) if t>-99 else 0
    dr.text((x+4,y+h+7),f'{T//60}:{T%60:02d}' if t>-99 else '—',font=f,fill='#ffd23f');dr.text((x+74,y+h+7),s,font=f,fill='white')
im.save(f'../../Раскадровка/youtube_раскадровка_{E}.jpg',quality=86);print(E,round(off,2),'соңы',round(off+j[E]['cut'],1))
