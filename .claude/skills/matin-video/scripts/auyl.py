import sys,math,random,skia
sys.path.insert(0,"/home/user/Montazhbek/.claude/skills/matin-video/scripts")
import mereke as M
from mereke import fill,stroke,poly,twinkle,snow,badge,W,H
G=lambda a,b,cs,ps=None: skia.GradientShader.MakeLinear([a,b],cs,ps)
def gf(a,b,cs,ps=None): p=fill(0xFFFFFFFF);p.setShader(G(a,b,cs,ps));return p
def ridge(cv,y,amp,seed,cs,step=90):
    r=random.Random(seed);P=[(-40,H)];x=-40
    while x<W+step: P.append((x,y-amp*r.random()));x+=step*(.6+.8*r.random())
    P.append((W+80,H));p=poly(P);p.close();cv.drawPath(p,gf((0,y-amp),(0,y+260),cs));return P
def hill(cv,y,a,ph,cs):
    P=[(-20,H)]+[(x,y+a*math.sin(x/210+ph)+a*.4*math.sin(x/90+ph*2)) for x in range(-20,W+40,20)]+[(W+20,H)];p=poly(P);p.close();cv.drawPath(p,gf((0,y-a),(0,y+420),cs))
def tree(cv,x,y,s):
    cv.drawRect(skia.Rect.MakeXYWH(x-5*s,y-14*s,10*s,18*s),fill(0xFF2B2030))
    for i in range(4):
        w=(62-13*i)*s;yy=y-(12+36*i)*s;p=poly([(x-w,yy),(x,yy-66*s),(x+w,yy)]);p.close();cv.drawPath(p,fill(0xFF24406A));q=poly([(x-w*.62,yy-25*s),(x,yy-66*s),(x+w*.5,yy-31*s),(x+w*.1,yy-27*s),(x-w*.2,yy-35*s)]);q.close();cv.drawPath(q,fill(0xFFD9E6FF))
def house(cv,x,y,s,on,c=0xFF4A3A5E,t=0,big=False):
    cv.save();cv.translate(x,y);cv.scale(s,s)
    if on: cv.drawOval(skia.Rect.MakeLTRB(-210,-20,210,90),fill(0xFFFFB54A,.3,34,True))
    cv.drawRect(skia.Rect.MakeLTRB(-130,-130,130,0),gf((-130,0),(130,0),[c,0xFF2E2746]))
    for i in range(1,5): cv.drawLine(-130,-26*i,130,-26*i,stroke(0xFF1E1834,2,.45))
    cv.drawRect(skia.Rect.MakeLTRB(66,-250,98,-170),fill(0xFF3A2C48));cv.drawRoundRect(skia.Rect.MakeLTRB(60,-262,104,-244),8,8,fill(0xFFF1F6FF))
    for i in range(7):
        u=(t*.22+i/7)%1;cv.drawCircle(82+26*math.sin(u*5+i)+50*u,-270-230*u,12+30*u,fill(0xFFE8ECFF,.34*(1-u),10))
    r=skia.Path();r.moveTo(-168,-122);r.quadTo(-10,-236,0,-238);r.quadTo(10,-236,168,-122);r.quadTo(150,-104,128,-116);r.quadTo(90,-102,54,-116);r.quadTo(10,-100,-34,-116);r.quadTo(-80,-100,-120,-114);r.quadTo(-150,-102,-168,-122);r.close();cv.drawPath(r,gf((0,-238),(0,-104),[0xFFFFFFFF,0xFFB9CDF5]))
    for wx in (-62,48):
        b=skia.Rect.MakeXYWH(wx-34,-92,68,58)
        if on: cv.drawRect(b.makeOutset(26,26),fill(0xFFFFB23E,.55,22,True))
        cv.drawRect(b,gf((0,-92),(0,-34),[0xFFFFF2B8,0xFFFFB13D] if on else [0xFF26315C,0xFF1A2146]));cv.drawRect(b,stroke(0xFFF2E6D8 if on else 0xFF6E6A92,6));cv.drawLine(wx,-92,wx,-34,stroke(0xFFF2E6D8 if on else 0xFF6E6A92,4));cv.drawLine(wx,-66,wx,-92,stroke(0,0) if False else stroke(0xFFF2E6D8 if on else 0xFF6E6A92,4))
        cv.drawRoundRect(skia.Rect.MakeXYWH(wx-42,-36,84,11),5,5,fill(0xFFFFFFFF))
    cv.restore()
def aul(cv,t,dawn,lit):
    mix=lambda a,b:skia.Color(*[int(((a>>k)&255)*(1-dawn)+((b>>k)&255)*dawn) for k in (16,8,0)])
    cv.drawRect(skia.Rect.MakeWH(W,H),gf((0,0),(0,1150),[mix(0x0B1238,0x2B3F86),mix(0x1B2A66,0x8A6FB8),mix(0x3A4C94,0xFFB08A),mix(0x5A68AE,0xFFE0A6)],[0,.45,.8,1]))
    r=random.Random(5)
    for i in range(70): twinkle(cv,r.random()*W,r.random()*760,4+9*r.random()**2,(1-.75*dawn)*(.45+.55*math.sin(t*2+i*1.7)**2))
    cv.drawCircle(820,430,150,fill(0xFFFFF1C8,.3,70,True));m=skia.Path();m.addCircle(820,430,62);n=skia.Path();n.addCircle(850,412,58);cv.drawPath(skia.Op(m,n,skia.PathOp.kDifference_PathOp),fill(0xFFFFF3D0))
    ridge(cv,900,210,11,[mix(0xA9B8EA,0xFFD9C8),mix(0x4A5AA0,0x8E7CC0)]);ridge(cv,980,150,4,[mix(0x7F92D6,0xD8B4D8),mix(0x34437F,0x6A62A8)],70)
    hill(cv,1000,26,1,[mix(0xA8BBEE,0xF3D9EA),mix(0x5567AC,0x8F86C8)])
    for x,y,s in ((60,1030,.7),(140,1045,.9),(960,1020,.75),(1030,1040,1.0),(520,1000,.55)): tree(cv,x,y,s)
    for i,(x,y,s) in enumerate(((330,1060,.62),(600,1050,.55),(840,1078,.66))): house(cv,x,y,s,lit>3+i,t=t+i)
    hill(cv,1150,24,2.6,[mix(0xC5D4FA,0xFFEDF2),mix(0x6074B8,0xA79CD6)])
    for i,(x,y,s) in enumerate(((210,1240,1.05),(860,1262,1.1),(540,1330,1.35))): house(cv,x,y,s,lit>i,(0xFF5A3F5C,0xFF3F4A70,0xFF6A4150)[i],t+i*2)
    for x,y,s in ((30,1290,1.5),(1060,1330,1.6)): tree(cv,x,y,s)
    hill(cv,1400,22,.6,[mix(0xDCE7FF,0xFFF6F4),mix(0x4D5F9F,0x7C74B4)])
    cv.drawRect(skia.Rect.MakeLTRB(0,1380,W,H),gf((0,1380),(0,H),[0x00101A44,0xC0101A44,0xE0101A44],[0,.35,1]));snow(cv,t,90,.85)
if __name__=="__main__":
    import glob,subprocess
    f=lambda n:skia.Typeface.MakeFromFile(subprocess.check_output(["fc-match","-f","%{file}",n]).decode())
    F=[g for g in glob.glob("/home/user/Montazhbek/.claude/skills/**/*.ttf",recursive=True)];print(F)
    pf=skia.Typeface.MakeFromFile([g for g in F if "layfair" in g][0]);mf=skia.Typeface.MakeFromFile([g for g in F if "mont-bold" in g][0])
    M.ST.update(P={"date":["5 ҚАҢТАР","СЕЙСЕНБІ"]},st=[0],mf=mf)
    for k,(d,l,tx) in enumerate(((0.05,1,("Әне, бір терезенің","шамы жанды...")),(.95,9,("Сол терезелердің","бірі – сіздікі.")))):
        su=skia.Surface(W,H);cv=su.getCanvas();aul(cv,2.0+k,d,l);badge(cv,5)
        for j,x in enumerate(tx):
            fo=skia.Font(pf,86);X=540-fo.measureText(x)/2;cv.drawString(x,X,1560+j*112,fo,fill(0xFF000000,.5,10));cv.drawString(x,X,1556+j*112,fo,fill(0xFFFFF6E4 if j==0 else 0xFFFFC95A))
        su.makeImageSnapshot().save(f"/tmp/claude-0/s/676018761368/scratchpad/a{k}.png")
