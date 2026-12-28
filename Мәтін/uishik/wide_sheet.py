# wide_sheet.py EP out.jpg [t1,t2..] : әр көріністің 65%-ындағы кадр
import subprocess,json,sys,tempfile,os
from PIL import Image,ImageDraw
E,o=sys.argv[1:3];env={**os.environ,'EP':E}
if len(sys.argv)>3:ts=[float(x) for x in sys.argv[3].split(',')]
else:
    j=json.loads(subprocess.check_output(['node','wide_render.js','shots'],env=env));s=j['s']+[j['cut']];ts=[-1]+[round(a+(b-a)*.65,2) for a,b in zip(s,s[1:])]
d=tempfile.mkdtemp();subprocess.run(['node','wide_render.js','frames',','.join(map(str,ts)),d],check=True,env=env)
C=5;w,h=480,270;im=Image.new('RGB',(C*(w+6),-(-len(ts)//C)*(h+22)),'#222');dr=ImageDraw.Draw(im)
for i,t in enumerate(ts):x,y=i%C*(w+6),i//C*(h+22);im.paste(Image.open(f'{d}/f{i:02d}.jpg').resize((w,h)),(x,y));dr.text((x+4,y+h+4),str(t),fill='white')
im.save(o,quality=88)
