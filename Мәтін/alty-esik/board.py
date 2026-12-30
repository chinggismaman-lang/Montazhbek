# Раскадровка: python3 board.py <жұмыс папкасы> <шығатын папка>
import json,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
D=os.path.dirname(os.path.abspath(__file__));w,o=sys.argv[1:3];os.makedirs(w,exist_ok=True)
# қосымша: <аты> <басы> <соңы> <беттегі кадр> — тек осы аралық
name,A,B,per=(sys.argv[3:]+['alty-esik_раскадровка','0','999','15'][len(sys.argv)-3:])[:4]
al=json.loads(subprocess.check_output(['node',D+'/render.js','shots']));sh=[x for x in al if float(A)<=x[0]<float(B)]
ts=[a+(b-a)*.62 for a,b,_ in sh];n=len(ts);ps=[]
for k in range(4):
    d=f'{w}/{k}';os.makedirs(d,exist_ok=True);ps.append(subprocess.Popen(['node',D+'/render.js','frames',d,','.join(f'{t:.3f}' for t in ts[k::4])]))
assert not any(p.wait() for p in ps)
F=ImageFont.truetype(D+'/../../.claude/skills/montazh-kz/fonts/'+sorted(f for f in os.listdir(D+'/../../.claude/skills/montazh-kz/fonts') if f.endswith('.ttf'))[0],19)
F.set_variation_by_axes([650]);tw,thh,cap,cols=306,544,84,5;per=int(per);k0=al.index(sh[0])
for pg in range((n+per-1)//per):
    it=list(range(pg*per,min(n,(pg+1)*per)));rows=(len(it)+cols-1)//cols
    im=Image.new('RGB',(cols*(tw+14)+14,rows*(thh+cap+12)+14),'#f4efe6');dr=ImageDraw.Draw(im)
    for q,i in enumerate(it):
        x=14+q%cols*(tw+14);y=14+q//cols*(thh+cap+12);im.paste(Image.open(f'{w}/{i%4}/f{i//4:03d}.jpg').resize((tw,thh),Image.LANCZOS),(x,y))
        s=f'{k0+i+1}. {sh[i][0]:.1f}–{sh[i][1]:.1f} с  {sh[i][2]}';L=[''];
        for v in s.split():
            if dr.textlength(L[-1]+' '+v,font=F)>tw:L.append(v)
            else:L[-1]=(L[-1]+' '+v).strip()
        for j,l in enumerate(L[:3]):dr.text((x,y+thh+6+j*25),l,font=F,fill='#2a2140')
    im.save(f'{o}/{name}_{pg+1}.jpg',quality=88)
print(n,'кадр')
