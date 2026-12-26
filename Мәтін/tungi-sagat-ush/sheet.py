import subprocess,sys,json
from PIL import Image,ImageDraw,ImageFont
H=sys.argv[1];tmp=sys.argv[2]
F=[(0.7,"0:00 Сағат 03:00","сағат тықылы + кернеулі ырғақ"),(2.4,"0:02 Әлем ұйықтап жатыр","жұмсақ whoosh"),(5.9,"0:05 Көзге енеміз, ғарыш","ғарыштық whoosh, өрлеу"),(7.9,"0:07 Төтенше жиналыс","дабыл + ауыр соққы"),(11.6,"0:09 Ең тәртіпті адам","оркестр басталады"),
(13.4,"0:12 Тау шыңы, 06:00","swoosh + pop"),(14.7,"0:14 Он шақырым","swoosh + pop"),(16.3,"0:15 Ағылшын тілі","swoosh + pop"),(18.02,"0:17 Алтын пиджак, 4 экран","swoosh + pop + тиын"),(18.6,"0:18 Басы ашылады","zoom-whoosh"),
(21.6,"0:19 Менеджерлер, тақта","маркер, кеңсе шуы"),(23.6,"0:22 Динамик","барабан күшейеді"),(26.6,"0:25 Кроссовка айналады","жылтыр шыңыл"),(31.35,"0:30 Оятқыш қосылады","click + шыңыл"),(35.3,"0:33 2 сағат 54 минут","тез тықыл + соққы"),
(37.1,"0:36 Рухың мықты!","музыканың шырқау шегі"),(38.8,"0:38 Бір секунд","музыка кілт үзіледі"),(41.9,"0:39 Таңғы 06:00","пластинка «сырр», оятқыш"),(43.9,"0:42 Арман ғайып болды","«пуф» ×2"),(49.7,"0:45 Бір түйір жәндік","мұңлы тромбон"),
(53.2,"0:51 Бастық пен батырма","қатты батырма + пиццикато"),(53.7,"0:53 Оятқыш өшеді","beep"),(59.4,"0:55 Келесі аптадан","қағаз парағы, pop"),(62.95,"1:00 Көрпе, қайта 03:00","тықыл қайтады, pop"),(65.8,"1:03 Досыңа жібер","ұшу swoosh + pop")]
subprocess.run(["node",H+"/shot.js",tmp,*[str(f[0]) for f in F],"cover"],check=True)
w,h,c=432,768,5;pad=24;cap=112;rows=5
im=Image.new("RGB",(c*(w+pad)+pad,130+rows*(h+cap+pad)),"#140B2E");d=ImageDraw.Draw(im)
R=ImageFont.truetype(".claude/skills/matin-video/fonts/Rubik.ttf",29);B=ImageFont.truetype(".claude/skills/matin-video/fonts/Rubik.ttf",54);Q=ImageFont.truetype(".claude/skills/matin-video/fonts/Rubik.ttf",25)
for f in(R,B):
    try:f.set_variation_by_axes([700])
    except Exception:pass
d.text((pad,34),"Түнгі сағат үш — раскадровка (1:08)",font=B,fill="#FFE14A")
for i,(t,a,b) in enumerate(F):
    x=pad+i%c*(w+pad);y=120+i//c*(h+cap+pad)
    im.paste(Image.open(f"{tmp}/{t}.jpg").resize((w,h),Image.LANCZOS),(x,y));d.text((x,y+h+12),a,font=R,fill="white");d.text((x,y+h+54),b,font=Q,fill="#9FE8FF")
im.save("Раскадровка/tungi-sagat-ush_раскадровка.jpg",quality=88)
Image.open(f"{tmp}/cover.jpg").save("Раскадровка/tungi-sagat-ush_обложка.jpg",quality=93)
