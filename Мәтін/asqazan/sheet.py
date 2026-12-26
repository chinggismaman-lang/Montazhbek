import subprocess,sys,json
from PIL import Image,ImageDraw,ImageFont
H=sys.argv[1];tmp=sys.argv[2]
F=[(0.75,"0:00 Жасыл тамшы, шеге","көңілді маримба, тамшы"),(1.35,"0:01 Шеге ысылдайды","«пш-ш-ш», көпіршіктер"),(6.6,"0:05 Темір ериді","қатты ысылдау"),(8.1,"0:07 Баланың асқазаны екен","артқа шегіну whoosh"),(10.6,"0:10 Тұз қышқылы","pop"),
(12.45,"0:12 Алма түседі","«шөлп» + жылтыр"),(13.12,"0:13 Нан түседі","«шөлп» + жылтыр"),(15.2,"0:14 Микробтар қорқады","күлкілі шиқыл"),(15.75,"0:15 Микробтар ериді","«пуф» + сиқырлы жылтыр"),(17.5,"0:17 Қызық сұрақ","барабан дыбысы"),
(20.9,"0:18 Азулы толқын","ыңыранған бас дыбыс"),(23.95,"0:21 Экран қатады, «?»","музыка тоқтайды, boing"),(25.6,"0:24 Микроскоп жақындайды","zoom, музыка қайтады"),(28.4,"0:28 Қорғаныс шебі","pop + жылтыр"),(31.5,"0:29 Гель шашатын жасушалар","«пф-пф», bloop"),
(33.6,"0:33 Шырышты қабат","жұмсақ дірілдеу"),(35.5,"0:34 Сауыт","жарқын жылтыр"),(38.4,"0:36 Батут сияқты серпіледі","резеңке boing"),(40.6,"0:39 Тайып кетеді","сырғанау ысқырығы"),(43.6,"0:42 Шаршаған жасуша","баяу, жұмсақ әуен"),
(46.2,"0:45 Күнтізбе 1–5 күн","қағаз ауысуы"),(47.6,"0:47 «Бестік»","ding + алақан соғу"),(51.2,"0:48 Асқазан жөнделді","балға, сиқырлы жылтыр"),(56.05,"0:55 Алма тістейді","«қытыр»"),(60.2,"0:58 Рақмет, асқазан!","жылы финалдық аккорд")]
subprocess.run(["node",H+"/shot.js",tmp,*[str(f[0]) for f in F],"cover"],check=True)
w,h,c=432,768,5;pad=24;cap=112;rows=5
im=Image.new("RGB",(c*(w+pad)+pad,130+rows*(h+cap+pad)),"#3A0A2E");d=ImageDraw.Draw(im)
R=ImageFont.truetype(".claude/skills/matin-video/fonts/Rubik.ttf",29);B=ImageFont.truetype(".claude/skills/matin-video/fonts/Rubik.ttf",54);Q=ImageFont.truetype(".claude/skills/matin-video/fonts/Rubik.ttf",25)
for f in(R,B):
    try:f.set_variation_by_axes([700])
    except Exception:pass
d.text((pad,34),"Асқазан — раскадровка (1:01)",font=B,fill="#FFE14A")
for i,(t,a,b) in enumerate(F):
    x=pad+i%c*(w+pad);y=120+i//c*(h+cap+pad)
    for r in range(29,18,-1):
        G=ImageFont.truetype('.claude/skills/matin-video/fonts/Rubik.ttf',r);G.set_variation_by_axes([700])
        if d.textlength(a,font=G)<w: break
    im.paste(Image.open(f"{tmp}/{t}.jpg").resize((w,h),Image.LANCZOS),(x,y));d.text((x,y+h+12),a,font=G,fill="white");d.text((x,y+h+54),b,font=Q,fill="#9FE8FF")
im.save("Раскадровка/asqazan_раскадровка.jpg",quality=88)
Image.open(f"{tmp}/cover.jpg").save("Раскадровка/asqazan_обложка.jpg",quality=93)
