"""board.py <бөлім> <кадр папкасы> — уақыты, сипаты, дыбысы бар раскадровка (p<N>.board.json)"""
import sys,json,glob,os
from PIL import Image,ImageDraw,ImageFont
n,d=sys.argv[1:3]; D=os.path.dirname(os.path.abspath(__file__)); B=json.load(open(f'{D}/p{n}.board.json'))
def F(z,w):
    f=ImageFont.truetype(D+'/../.claude/skills/montazh-kz/fonts/Montserrat.ttf',z); f.set_variation_by_axes([w]); return f
def wrap(dr,s,f,w):
    o=['']
    for q in s.split():
        if dr.textlength((o[-1]+' '+q).strip(),font=f)>w: o.append('')
        o[-1]=(o[-1]+' '+q).strip()
    return o
W,H,C=440,782,4; CH=H+190
pages=[B['frames'][i:i+12] for i in range(0,len(B['frames']),12)]
for pi,pg in enumerate(pages):
    rows=-(-len(pg)//C); im=Image.new('RGB',(C*(W+20)+20,110+rows*CH),'#15121c'); dr=ImageDraw.Draw(im)
    dr.text((24,30),f"{B['title']}   ·   {pi+1}/{len(pages)} бет",font=F(42,800),fill='#ffd21f')
    for i,(t,cap,snd) in enumerate(pg):
        x=20+(i%C)*(W+20); y=105+(i//C)*CH; im.paste(Image.open(f'{d}/f{t:06.2f}.jpg').resize((W,H),Image.LANCZOS),(x,y)); y+=H+8
        dr.text((x,y),'%d:%04.1f'%(t//60,t%60),font=F(26,900),fill='#ffd21f'); y+=34
        for l in wrap(dr,cap,F(23,700),W): dr.text((x,y),l,font=F(23,700),fill='#fff'); y+=29
        for l in wrap(dr,'Дыбыс: '+snd,F(21,500),W): dr.text((x,y),l,font=F(21,500),fill='#7fe0ff'); y+=26
    im.save(f'{D}/../Раскадровка/shekara-{n}_раскадровка_{pi+1}.jpg',quality=88)
