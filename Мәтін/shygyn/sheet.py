import subprocess,sys,json
from PIL import Image,ImageDraw,ImageFont
H=sys.argv[1];tmp=sys.argv[2]
F=[(2.1,"0:00 Жалықтыратын фильм","bass hit, минимал-электроника"),(4.85,"0:03 Аяғын өзі байлайды","шынжыр сылдыры, құлып «сырт»"),(6.8,"0:05 «НЕГЕ?»","ауыр bass hit"),(10.0,"0:09 Түпсіз шұңқыр ашылады","sub-гуіл, орындық құлайды"),(11.7,"0:10 Термин","әр сөзге соққы"),
(13.5,"0:12 Тиын, құмсағат лақтырады","тиын жаңғырығы, құм сусылы"),(16.2,"0:15 Магнит ішке тартады","синтезатор гуілі күшейеді"),(17.5,"0:16 Дабыл шамы","қысқа beep дабылы"),(20.6,"0:19 Кеңсеге жабысқан","whoosh + thud"),(23.0,"0:22 Сынған доңғалақ","whoosh + thud, сықыр"),
(25.4,"0:23 Қызыл жіп","whoosh + thud, керілу"),(26.8,"0:26 Шұңқырға құлдилау","құлау дыбысы, сосын тыныштық"),(29.6,"0:28 Шыны сынады, түтін","шыны + sub-drop"),(31.4,"0:29 Кинетикалық жазу","әр сөзге терең соққы"),(34.8,"0:33 Ертеңгі уақыт қолыңда","көгілдір, жылы нота"),
(37.5,"0:36 Түбі тесік шелек","су ағуы, жылдам тықыл"),(41.6,"0:40 Шығын еселенеді","кернеудің шырқау шегі"),(42.9,"0:42 Шұңқыр қатып қалады","дыбыс кілт басылады"),(44.0,"0:43 Көгілдір лазер кеседі","«shing», ашық аккорд"),(47.9,"0:45 Басты сұрақ","әр сөзге таза соққы"),
(51.0,"0:50 «Дәл қазір тоқта»","кең импульс"),(52.5,"0:51 Алға жүреді","нық қадамдар"),(54.6,"0:54 Шұңқыр нүктеге айналады","сөну дыбысы"),(56.4,"0:55 Таза жол","сенімді синтезатор"),(58.3,"0:57 «Сақтап ал»","click + соңғы нота")]
subprocess.run(["node",H+"/shot.js",tmp,*[str(f[0]) for f in F],"cover"],check=True)
w,h,c=432,768,5;pad=24;cap=112;rows=5
im=Image.new("RGB",(c*(w+pad)+pad,130+rows*(h+cap+pad)),"#16161D");d=ImageDraw.Draw(im)
R=ImageFont.truetype(".claude/skills/matin-video/fonts/Rubik.ttf",29);B=ImageFont.truetype(".claude/skills/matin-video/fonts/Rubik.ttf",54);Q=ImageFont.truetype(".claude/skills/matin-video/fonts/Rubik.ttf",25)
for f in(R,B):
    try:f.set_variation_by_axes([700])
    except Exception:pass
d.text((pad,34),"Шығынға бату қателігі — раскадровка (0:59)",font=B,fill="#FFE14A")
for i,(t,a,b) in enumerate(F):
    x=pad+i%c*(w+pad);y=120+i//c*(h+cap+pad)
    for r in range(29,18,-1):
        G=ImageFont.truetype('.claude/skills/matin-video/fonts/Rubik.ttf',r);G.set_variation_by_axes([700])
        if d.textlength(a,font=G)<w: break
    im.paste(Image.open(f"{tmp}/{t}.jpg").resize((w,h),Image.LANCZOS),(x,y));d.text((x,y+h+12),a,font=G,fill="white");d.text((x,y+h+54),b,font=Q,fill="#9FE8FF")
im.save("Раскадровка/shygyn_раскадровка.jpg",quality=88)
Image.open(f"{tmp}/cover.jpg").save("Раскадровка/shygyn_обложка.jpg",quality=93)
