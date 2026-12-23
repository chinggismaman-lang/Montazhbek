#!/usr/bin/env python3
"""python3 render.py sfx|video|mux <words.json> <voice.mp3> <out.mp4>  — «түнгі триллер» рендері"""
import sys,json,re,subprocess,os,wave
import numpy as np
cmd,dj,voice,out=sys.argv[1:5]; D=json.load(open(dj)); SR=44100; here=os.path.dirname(os.path.abspath(__file__))
wd='.matin/'+os.path.basename(dj).split('.')[0]; os.makedirs(wd,exist_ok=True); L=int(D['dur']*SR)
nz=lambda s:re.sub(r'[^\w-]','',s.lower())
def A(w,n=0): return [k['s'] for k in D['words'] if nz(k['w'])==nz(w)][n]
R=np.random.default_rng(5); T=lambda d:np.arange(int(d*SR))/SR
def lp(x,f):
    F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F/(1+(q/f)**4),len(x))
def hp(x,f): return x-lp(x,f)
def noise(d): return R.normal(0,.4,int(d*SR))
mix=np.zeros(L+SR*4)
def put(t,x,g=1):
    i=max(0,int(t*SR)); mix[i:i+len(x)]+=x[:len(mix)-i]*g
def boom(d=1.6):
    t=T(d);return np.sin(2*np.pi*(42*t+14*(1-np.exp(-t*9))/1.6))*np.exp(-t*3)+lp(noise(d),180)*np.exp(-t*9)
def heart():
    def k(f):t=T(.22);return np.sin(2*np.pi*(f*t+2.2*(1-np.exp(-t*30))))*np.exp(-t*20)
    x=np.zeros(int(.6*SR));a=k(52);x[:len(a)]+=a;i=int(.24*SR);x[i:i+len(a)]+=k(46)*.7;return x
def buzz(d=.55): t=T(d);return lp(np.sign(np.sin(2*np.pi*155*t))*.5+np.sin(2*np.pi*78*t)*.6,900)*np.minimum(1,t*60)*np.minimum(1,(d-t)*40)
def ding(f=880,d=.9): t=T(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*7)*np.minimum(1,t*400)
def click(): t=T(.05);return hp(noise(.05),1500)*np.exp(-t*110)
def shutter():
    x=np.zeros(int(.3*SR));c=click();x[:len(c)]+=c;i=int(.085*SR);x[i:i+len(c)]+=c*.8;return x+np.pad(hp(noise(.08),2500)*np.linspace(.35,0,int(.08*SR)),(int(.02*SR),len(x)-int(.08*SR)-int(.02*SR)))
def whoosh(d=.5): t=T(d);return hp(lp(noise(d),2200),250)*np.sin(np.pi*t/d)**2
def crack():
    x=np.zeros(int(1*SR))
    for i in range(16):
        c=click()*(1-i/22);j=int((i*.045+R.random()*.03)*SR);x[j:j+len(c)]+=c
    return x
def tick(f=2200): t=T(.04);return np.sin(2*np.pi*f*t)*np.exp(-t*140)
def drone(a,b,f,g,up=0):
    t=T(b-a);x=sum(np.sin(2*np.pi*q*t+i)*w for i,(q,w) in enumerate([(f,1),(f*1.006,.8),(f*1.5,.35),(f*2.01,.25),(f*3.02,.1*(1+up))]))*(.8+.2*np.sin(2*np.pi*.13*t))
    put(a,x*np.minimum(1,t/.5)*np.minimum(1,(b-a-t)/.5)*(1+up*t/(b-a)),g)
def sfx1():
    q=A('Қуат'); w=A('Әйелі'); k=A('Кешкі'); e=D['voice']
    drone(0,A('Ал'),55,.05,.7); drone(q-3,w+.3,65.4,.028); drone(w-.2,A('Қуат',1)+.3,73.4,.026); drone(A('Қуат',1)-.2,e,55,.05,1.1)
    put(A('скриншот')+.45,shutter(),.8); put(A('саусағы'),boom(.8),.25); put(A('бүкіл'),crack(),.45); put(A('өмірі'),boom(),.4)
    for i in range(4): put(A('Дүйсенбі')+i*.95,tick(),.16)
    put(A('дірілдеді')-.05,buzz(),.3)
    put(A('Сенбі')-.1,boom(),.42)
    for i in range(18): put(A('бір',3)+i*.055,tick(1500+i*40),.09)
    put(A('бір',3)+1.02,boom(),.4); put(A('Әйтпесе')-.08,ding(520,.4),.09)
    for t in (A('бастығың'),A('Қайын')): put(t-.05,boom(.9),.35)
    for t in (A('Қай'),A('Сол'),A('Бір',4),A('бастығын')-.1,A('Қайын',1)-.1): put(t-.12,whoosh(.32),.34)
    put(A('деген'),boom(),.5)
    t=A('бір',3)
    while t<A('Сонда')+2.2: put(t,heart(),.4); t+=.78 if t>A('Қай') else .98
    for i in range(5): put(A('Сонда')-.05+i*.14,click(),.35)
    a=A('екі')-.1; b=A('ас',1)
    for i in range(22): put(a+(b-a)*i/22,tick(2600-i*50),.1)
    put(a,np.flip(whoosh(b-a+.1)),.4); put(b,ding(660,1.2),.05)
    put(A('қызына'),whoosh(.6),.13); put(A('скриншоттады')+.05,shutter(),.85); put(A('жіберді'),whoosh(.5),.3); put(A('жіберді')+.32,ding(1046,.6),.12)
    put(A('өшіріп')+.45,lp(hp(noise(.3),500),3500)*np.linspace(1,0,int(.3*SR))**2,.3); put(A('кәсіби')-.1,boom(2),.36)
    put(w,lp(noise(9.8),700)*np.minimum(1,T(9.8))*np.minimum(1,9.8-T(9.8)),.018)
    for i in range(5): put(A('Сыйақысын')+.35+i*.3,ding(2093,.35),.035)
    for i in range(6): put(A('Бір',6)-.15+i*.12,tick(),.12)
    n=A('жарқ')-.05; put(n,buzz(.35),.24); put(n+.05,ding(988,.9),.14); put(A('бастығы')-.05,boom(),.34)
    t=A('Жазған')
    while t<A('Ішімізде')-.7: put(t,heart(),.3); t+=.72
    put(A('Ішімізде')-.35,ding(740,.8),.11); put(A('сатқын'),boom(2.2),.34); put(e+.05,boom(2),.6); put(e+.5,drone_tail(),.1)
def save():
    x=mix[:L]; x=np.tanh(x*1.1); x[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))
    with wave.open(wd+'/sfx.wav','wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((x*.9*32767).astype(np.int16).tobytes())
def P(q):
    q=[nz(w) for w in q.split()]; W=[nz(k['w']) for k in D['words']]
    return next(D['words'][i]['s'] for i in range(len(W)) if W[i:i+len(q)]==q)
def beats(a,b,step,g):
    while a<b: put(a,heart(),g); a+=step
def sfx2():
    e=D['voice']; k=P('Кешкі ас'); z=P('Жұмаға'); n=A('Бейсенбі')
    drone(0,P('Енді ақша'),55,.05,.8); drone(P('Енді ақша')-.2,k+.2,58.3,.04); drone(k-.2,z+.2,73.4,.026); drone(z-.2,n+.2,65.4,.032); drone(n-.2,e,55,.055,1.2)
    put(A('сатқын'),boom(1.6),.34); put(A('Дүйсенбіде')-.1,ding(740,.7),.1); put(A('IT'),boom(1),.24)
    for i in range(3): put(A('үш')-.25+i*.32,tick(1700),.2)
    beats(P('Қуат хабарламаны'),P('Бәрі түсінікті')-.3,.9,.28)
    for i in range(5): put(P('Арқасынан')+i*.3,ding(1500-i*120,.3),.03)
    put(P('Бәрі түсінікті')-.2,whoosh(.3),.35); put(P('Бәрі түсінікті'),boom(1),.36)
    for i in range(3): put(P('Бопсалаушы алыста')+i*.42,ding(1180,.5),.05+.02*i)
    put(A('үстелде')-.1,boom(1.3),.36); put(A('Сәрсенбі')-.1,whoosh(.4),.2)
    r=np.random.default_rng(3); t=P('Біреуі пернетақтаны')
    while t<P('Біреуі кофе')-.15: put(t,click(),.2+.12*r.random()); t+=.07+.07*r.random()
    put(P('Біреуі кофе')-.15,whoosh(.25),.22); put(A('ішіп')+.1,ding(2300,.25),.04)
    put(A('Біреуінің')-.15,whoosh(.25),.22); put(A('дірілдейді')-.1,buzz(.6),.26)
    put(P('Бәрі күдікті')-.1,boom(1.3),.42); beats(P('Бәрі күдікті')+.6,A('Жымиды')-.2,1.0,.26)
    put(P('Отбасымен')-.15,whoosh(.35),.16); put(A('әріптесі'),lp(hp(noise(.3),900),5000)*.5,.18); put(P('Сенбідегі')-.15,whoosh(.35),.16)
    put(A('Жымиды')+.08,ding(1760,1.3),.08); put(A('Жымиды'),boom(1.2),.26)
    for i in range(6): put(P('Сосын телефонын')+.2+i*.35,lp(noise(.09),500)*np.exp(-T(.09)*40),.6-.06*i)
    put(P('Дәл өзі')-.35,np.flip(whoosh(.35)),.3); put(P('Дәл өзі')+.35,boom(1.2),.34)
    put(A('табылды')+.08,boom(.7),.42); put(A('табылды')+.08,click(),.6)
    for i in range(12): put(P('Ақша бар')-.05+i*.045,click(),.22)
    for i in range(4): put(P('Бірақ үйдегі')+.1+i*.5,ding(1320,.18),.05)
    for i in range(3): put(A('қатал')-.12+i*.16,np.sign(np.sin(2*np.pi*440*T(.1)))*.4,.1)
    put(k,lp(noise(z-k),600)*np.minimum(1,T(z-k)),.014)
    for i in range(4): put(k+.4+i*.7,ding(2900+r.random()*500,.2),.022)
    put(P('хабарлама келді')-.1,ding(660,1),.07); put(P('хабарлама келді')+.05,ding(880,1),.05); put(A('жаба'),lp(click(),1500),.5)
    for i in range(8): put(P('Ол өз')+i*.18,tick(900),.06)
    for i in range(3): put(A('бәрін')-.1+i*.3,ding(1046+i*130,.4),.06)
    for i in range(7): put(P('Ешкім ештеңе')+.02+i*.13,tick(700),.12)
    put(P('Ешкім ештеңе')+.6,boom(1.2),.2)
    for i in range(3): put(n+i*.62,ding(392,1.6),.05)
    v=P('дірілдеді')-.1; put(v,buzz(),.32); put(v,boom(1),.22); beats(v+.7,P('Ол тойдың')-.2,.76,.3)
    put(P('Бопсалаушы ақшаны'),ding(520,.5),.08); put(A('қайда'),boom(.6),.26)
    put(P('Ол тойдың')-.5,np.flip(whoosh(.5)),.22); put(A('мекенжайын')-.05,boom(2),.36); put(A('біледі')+.35,boom(1.2),.2)
    put(e+.05,boom(2),.6); put(e+.5,drone_tail(),.1)
def sfx3():
    e=D['voice']; q=P('Тойхананы қайдан'); t1=P('Ертеңіне'); b=P('Ал түсте'); w=P('Әйелі оның'); j=A('Жұма'); g=P('Қуат оны'); z=P('Ертең сатқын'); x=P('Ол тұзақтың')
    # әйелі қаламға қараған жер (w..j) әдейі тыныш: тек бөлме шуы
    drone(0,q-.1,55,.055,1); drone(q-.3,t1+.1,58.3,.04,.4); drone(t1-.2,b+.1,73.4,.024); drone(b-.2,w-.1,65.4,.034); drone(j,g+.2,65.4,.026); drone(g-.2,z+.2,58.3,.036,.6); drone(z-.2,e,55,.05,1.3)
    put(0,whoosh(.4),.3); put(A('крафт-конверт')-.1,boom(1.2),.34); put(P('Сенбі он')-.1,ding(520,.5),.09); put(P('он бір')-.05,boom(1),.3); put(P('Тойхананың ресепшніне')-.1,ding(520,.5),.08)
    r=np.random.default_rng(7)
    for a,d in ((P('он сегізінші'),.95),(A('техникалық'),1.05),(A('қызметке')+.35,.35),(A('қанша')-.1,.35),(A('апаратынын'),.4),(A('есептеді'),.4)):
        t=a
        while t<a+d: put(t,hp(lp(noise(.09),4200),1200)*np.sin(np.pi*T(.09)/.09),.16+.1*r.random()); t+=.1
    put(P('Артыңа қарама')-.35,np.flip(whoosh(.4)),.3); put(A('қарама')-.05,boom(1.6),.45); beats(.9,P('Артыңа қарама'),1,.24)
    put(A('қайдан')-.05,ding(392,1),.07); put(P('Әрине біледі')-.1,shutter(),.3); put(A('тойға')-.1,whoosh(.3),.18)
    put(P('Кеңседегі')-.15,whoosh(.25),.22); put(A('жымиыс')+.05,ding(1760,1.2),.07); put(P('Дәліздегі')-.15,whoosh(.25),.22); put(A('қоңырау')-.1,buzz(.6),.26)
    put(P('Бәрі орнына')-.05,whoosh(.5),.24); put(P('Бәрі орнына')+.5,boom(1.2),.42); put(P('Бәрі орнына')+.5,click(),.7)
    put(t1+.1,whoosh(1.2),.2); put(A('актер')-.1,ding(660,1),.05); put(A('актер'),boom(1),.24)
    for i in range(6): put(P('Әйелінің көзінше')+i*.9,tick(1500),.05)
    put(b-.1,whoosh(.35),.26)
    for i in range(16): put(A('бір')+.0+i*.065,tick(1700+i*30),.08)
    for i in range(14): put(A('миллион')-.8+i*.13+.45,lp(hp(noise(.08),900),6000)*np.linspace(1,0,int(.08*SR)),.32)
    put(w-.1,lp(noise(j-w),600)*np.minimum(1,T(j-w))*np.minimum(1,(j-w)-T(j-w)),.014)
    put(j-.1,boom(1.2),.34)
    for i in range(3): put(P('Есік қағылды')+.02+i*.22,lp(noise(.12),420)*np.exp(-T(.12)*35),1.5)
    put(A('Пиндуодуодан')-.05,ding(880,.7),.08); put(P('Бағасы')-.35,whoosh(.4),.24); put(A('мың')-.1,ding(1568,.6),.09); put(P('Жоғалған')-.15,whoosh(.3),.16); put(A('GPS')-.5,ding(1046,.6),.09)
    for i in range(48): put(P('Екі ай')-.05+i*.024+(i>23)*.0,tick(1900+i*10),.045)
    put(P('Дәл керек'),boom(.8),.22); put(A('керек')+.05,ding(1318,.7),.09)
    put(A('қосты')-.05,click(),.8); put(A('қосты'),ding(988,.5),.1)
    for i in range(3): put(A('жанды')-.45+i*.62,ding(1318,.7),.12-.03*i)
    put(A('емес')-.1,whoosh(.4),.16); put(A('Аңшы')-.4,np.flip(whoosh(.4)),.36); put(A('Аңшы')-.02,boom(1.8),.5)
    put(P('Маякты')-.1,whoosh(.3),.18); put(A('түбіне')-.3,whoosh(.7),.24); put(A('тықты')+.05,boom(.6),.24); put(P('Аузын')-.1,whoosh(.35),.22); put(A('мұқият')-.1,hp(lp(noise(.95),3800),700)*np.minimum(1,T(.95)*12)*np.minimum(1,(.95-T(.95))*12),.13)
    for i in range(7): put(A('өз')-.4+i*.214,lp(noise(.09),480)*np.exp(-T(.09)*40),.75)
    s=A('түседі')-.02; put(s,boom(1.3),.42); put(s,hp(noise(.12),1800)*np.exp(-T(.12)*45),.5); put(s,ding(1870,.7),.1); put(s,ding(2510,.5),.07)
    put(P('Қуат солай')-.1,whoosh(.3),.16); beats(x-.3,A('кімге')-.2,.7,.26); beats(A('кімге')+.55,A('білмейтін')-.2,.6,.3)
    for i in range(2): put(x-.25+i*.5,ding(1318,.5),.07)
    put(A('кімге')-.05,boom(1.4),.34); put(A('білмейтін')+.1,hp(noise(.12),1800)*np.exp(-T(.12)*45),.35); put(A('білмейтін')+.1,boom(1),.26)
    put(e+.05,boom(2),.6); put(e+.5,drone_tail(),.1)
def pluck(f,d=1.1): t=T(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(3.5+k*1.6))/k for k in range(1,7))*np.minimum(1,t*500)
def crowd(a,b,g):
    """той шуы: алыстағы үн, жұмсақ"""
    n=int((b-a)*SR);t=np.arange(n)/SR;x=lp(hp(R.normal(0,.4,n),220),900)*(.7+.3*np.sin(2*np.pi*.7*t)*np.sin(2*np.pi*1.9*t)); put(a,x*np.minimum(1,t/.3)*np.minimum(1,(b-a-t)/.3),g)
def clink(): return ding(2790,1.3)+.7*ding(3720,1.3)+.4*ding(5210,1.3)
def sfx4():
    e=D['voice']; c=P('Сағат он'); w=P('Әйелі қызын'); k=P('Қуат жан-жағына'); h=P('Он екі'); ay=P('Әйелі де тұрды'); q=P('Қуат оны'); r=P('Әріптесі қайтып'); y=P('Әйелі де жанына'); kt=P('Қолға түстің'); d=P('Асаба тілек'); n=P('Нүкте қозғалып'); z=P('Және дәл')
    crowd(0,c-.3,.16); crowd(w-.1,k,.09); crowd(h+.9,P('Он екі де'),.07); crowd(ay-.1,q,.08); crowd(r,kt-.1,.08); crowd(d-.1,n-.1,.09)
    drone(c-.35,w,55,.05,.6); drone(k-.1,h+.9,58.3,.045,.7); drone(P('Он екі де')-.1,ay,61.7,.034); drone(q-.1,r+.1,55,.045,1); drone(kt-.1,d,49,.05); drone(n-.4,z-1.2,55,.04,1.6); drone(z-.2,e,49,.055,1)
    for i,(f,o) in enumerate(((196,0),(294,.17),(196,.34),(294,.43),(330,.6),(294,.77),(392,.94),(294,1.11),(330,1.28))): put(.1+o,pluck(f,.8),.09)
    for i,(f,o) in enumerate(((294,0),(392,.12),(294,.2),(440,.32),(392,.44),(294,.52),(392,.64))): put(A('Домбыра')-.08+o,pluck(f,.7),.13)
    put(A('ыдыстың')+.34,clink(),.09); put(A('ыдыстың')+.9,clink(),.04)
    put(c-.35,np.flip(whoosh(.35)),.3); put(P('он бір елу')-.1,boom(1.5),.42)
    for i in range(3): put(c+i*.45,tick(1500),.14)
    put(k-.1,whoosh(.3),.2); put(A('қарады')-.12,whoosh(.3),.26); beats(k+.3,A('Конвертті')-.2,.62,.28)
    put(A('суырды')-.25,hp(lp(noise(.5),4200),900)*np.sin(np.pi*T(.5)/.5)**2,.3); put(A('қойды')+.02,lp(noise(.12),420)*np.exp(-T(.12)*32),1.2); put(A('қойды')+.12,ding(1975,.9),.05)
    put(P('Он сегізінші')-.2,whoosh(.4),.14)
    for i in range(6): put(P('Артына қараған')+i*.21,lp(noise(.09),480)*np.exp(-T(.09)*40),.7-.07*i)
    put(h-.05,ding(330,2),.09); put(h-.05,ding(415,2),.05); put(P('Көзі арғы')-.1,whoosh(.4),.2)
    put(P('бір минут Әріптесі')-.08,click(),.9); put(P('бір минут Әріптесі')-.05,boom(1.2),.38)
    put(P('Әріптесі телефонына')-.05,buzz(.4),.2); put(A('Орнынан'),whoosh(.35),.16); put(A('Фойеге')-.1,whoosh(.4),.22)
    for i in range(4): put(A('Фойеге')+.1+i*.22,lp(noise(.09),480)*np.exp(-T(.09)*40),.6)
    put(P('Көзі есікте')-.1,np.flip(whoosh(.35)),.24)
    for m in ('Бір минут Екі','Екі минут','Үш минут'): put(P(m)-.06,boom(.9),.38); put(P(m)-.06,tick(1200),.3)
    beats(q+.2,r-.1,.6,.28); put(r,whoosh(.45),.3); put(A('келді')-.05,boom(1),.26)
    put(kt-.1,shutter(),.6); put(kt,boom(1.4),.42); put(A('түстің')-.05,boom(1),.36); put(A('түстің')-.02,click(),.8)
    for i,f in enumerate((294,392,440,392,294)): put(d+i*.2,pluck(f,.6),.07)
    put(P('дастарқан астынан')-.05,whoosh(.5),.2); put(A('картаны')-.05,click(),.6); put(A('картаны'),ding(988,.6),.09)
    t=n-.1;b=P('Бері бұрылды')
    while t<P('Тағы жақындады')+.8:
        put(t,ding(1318 if t<b else 1174,.35),.075 if t<b else .1); t+=.62 if t<b else max(.2,.5-.16*(t-b))
    put(A('Бармады')-.05,boom(1.1),.34); put(b-.1,np.flip(whoosh(.4)),.26); put(P('Жақындады')-.05,boom(1),.32); put(P('Тағы жақындады')-.05,boom(1.2),.4)
    # ұзақ үнсіздік: тек жүрек соғысы
    beats(P('Тағы жақындады')+1.1,z-.2,.72,.42); put(z-.15,ding(1174,.5),.07); put(A('жанында'),ding(1174,.5),.07); put(A('тоқтады')-.02,ding(1174,1.4),.12); put(A('тоқтады')+.02,boom(1.3),.32)
    put(e+.05,boom(2),.6); put(e+.5,drone_tail(),.1)
def pad(a,b,fs,g):
    """жылы үн: жұмсақ аккорд"""
    t=T(b-a);x=sum(np.sin(2*np.pi*f*t+i)*(1+.2*np.sin(2*np.pi*(.3+.07*i)*t))/(1+i*.4) for i,f in enumerate(fs));put(a,x*np.minimum(1,t/.6)*np.minimum(1,(b-a-t)/.6),g)
def rustle(d,g=1): return hp(lp(noise(d),4200),900)*np.sin(np.pi*T(d)/d)**2*g
def sfx5():
    e=D['voice']; b=P('Көк нүкте'); s=P('әйелінің сөмкесінде'); q=P('Қуат басын'); w=P('Әйелі бауырсақ'); en=P('Ең қорқыныштысы'); f=P('Бір апта'); g=P('Әйелі айқайлаған'); h=P('Күйеуінің'); fo=P('Фойедегі үш'); j=P('Ал ол'); k=P('Әйелі телефонын'); l=P('Арғы үстелден'); m=P('Әйелі күйеуіне'); z=P('Ал парақшаңды'); u=P('үйде оқимыз')
    drone(0,w,49,.05,1); drone(en-.1,f,55,.04,.8); drone(h-.1,fo,65.4,.028); drone(fo-.1,j,55,.042,.8); drone(m,z-.4,58.3,.028)
    pad(w-.1,en,(196,247,294),.012); pad(f-.1,h,(174.6,220,261.6),.011); pad(j-.1,k+.1,(174.6,220,261.6,329.6),.014); pad(k-.1,l,(196,246.9,293.7,392),.016); pad(l-.1,m+.2,(196,246.9,293.7),.013)
    crowd(w-.1,en,.06); crowd(l-.1,m+1.2,.07)
    put(0,boom(1.2),.2); put(1.12,ding(1174,.6),.08)
    for i in range(3): put(b-.05+i*.5,ding(1318,.5),.09)
    put(s-.2,np.flip(whoosh(.4)),.24); put(A('сөмкесінде')-.05,boom(1.7),.42); put(s+.1,rustle(.35),.12)
    beats(q+.1,w-.2,.72,.36)
    put(A('алып'),lp(noise(.1),600)*np.exp(-T(.1)*30),.4); put(P('Діріл жоқ')-.1,ding(2300,.5),.03)
    put(en-.05,boom(1.2),.3); beats(en+.4,f-.2,.52,.36)
    put(f-.15,np.flip(whoosh(.45)),.24); put(A('скриншотты')-.1,shutter(),.6); put(A('кездейсоқ')-.05,whoosh(.5),.22); put(A('анасына')-.1,ding(1046,.8),.1)
    for t in (g,P('Ыдыс сындырған')): put(t,whoosh(.25),.14)
    for t in (A('жоқ',2),A('жоқ',3)): put(t-.05,boom(.7),.26)
    put(h-.1,whoosh(.35),.18); put(A('табысты')-.18,ding(988,.5),.08); put(A('табысты')-.06,ding(1318,.9),.09)
    r=np.random.default_rng(9);t=P('Хатты жазды')-.1
    while t<P('Мерзім қойды')-.2: put(t,click(),.2+.12*r.random()); t+=.06+.05*r.random()
    put(P('Мерзім қойды')-.1,whoosh(.25),.14); put(A('қойды')-.15,rustle(.35),.2)
    for i in range(4): put(A('Күтті')-.05+i*.16,tick(1500),.16)
    put(fo-.12,np.flip(whoosh(.5)),.3); put(A('үш')-.08,boom(1.1),.38); put(A('есіңізде')-.1,np.flip(whoosh(.6)),.22)
    put(A('алды')-.25,rustle(.4),.26); put(A('сөмкесіне')-.05,rustle(.6),.26); put(A('Болды')-.06,click(),1); put(A('Болды')-.04,boom(.9),.36); put(A('Болды')-.02,ding(2093,.4),.05)
    for i in range(3): put(A('үш',1)-.1+i*.42,ding((523,587,659)[i],1.1),.06)
    for i in range(5): put(P('ақша жинаған')-.05+i*.24,rustle(.14),.2)
    for i in range(9): put(P('Ипотеканы')+i*.09,tick(900+i*70),.07)
    put(P('бір жарым')-.1,boom(.9),.26)
    put(A('Қуатқа')-.05,whoosh(.55),.2); put(A('бұрды',1),ding(1318,.8),.08)
    put(P('Экранда түбіртек')-.1,rustle(.5),.14); put(A('жабылды')-.05,boom(1),.4); put(A('жабылды')-.03,click(),.8)
    for i,f_ in enumerate((784,988,1174,1568)): put(A('жабылды')+.05+i*.09,ding(f_,1.3),.06)
    put(A('көтерді')-.05,clink(),.05)
    put(A('еңкейді')-.15,whoosh(.4),.1); beats(P('Күлімсіреп'),A('сыбырлады')+.3,.9,.26)
    # үнсіздік, сосын маска түседі
    put(z+.45,whoosh(.6),.2); put(z+1.05,lp(noise(.12),420)*np.exp(-T(.12)*32),1.1); put(u-.06,boom(1.6),.36)
    put(e+.45,boom(2),.5); pad(e+.5,D['dur']-.1,(196,246.9,293.7,392),.02); put(e+1.15,ding(784,1.4),.06)
def sfxfilm():
    """фильм карточкалары: атауы, 5 тарау, соңы (film.js уақытымен бірдей)"""
    drone(0,4.2,49,.06,1); put(.05,np.flip(whoosh(.8)),.3); put(.85,boom(2.6),.75); put(.9,crack(),.12); put(1.5,ding(587,2),.07); put(1.7,ding(880,2),.05)
    for i in range(5):
        t=4.2+i*2.8; drone(t,t+2.8,(55,55,52,49,58.3)[i],.045,.8); put(t+.02,boom(2),.6); put(t+.3,whoosh(.4),.16); put(t+.42,ding((440,466,494,523,587)[i],1.8),.08); put(t+1.3,heart(),.35)
    t=18.2; pad(t,t+12,(196,246.9,293.7,392),.028); put(t+.4,boom(2),.4); put(t+1.5,ding(784,1.4),.06); put(t+2.8,ding(988,1.4),.06); put(t+6,ding(784,1.8),.03)
def sfx(): {'ep1':sfx1,'ep2':sfx2,'ep3':sfx3,'ep4':sfx4,'ep5':sfx5,'film':sfxfilm}[D.get('ep','ep1')](); save()
def drone_tail(): t=T(1.9);return (np.sin(2*np.pi*55*t)+.5*np.sin(2*np.pi*82.5*t))*np.exp(-t*1.2)
def seg(a,b,o,limit):
    """бір бөлік; тұрып қалса — limit секундтан соң тоқтатып, қайта іске қосады"""
    for k in range(3):
        if os.path.exists(o) and frames(o)==b-a: return
        n=subprocess.Popen(['node',here+'/shot.js',dj,'-',f'{a}:{b}'],stdout=subprocess.PIPE)
        f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',str(D['fps']),'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],stdin=n.stdout); n.stdout.close()
        try: f.wait(limit); n.wait(10)
        except subprocess.TimeoutExpired: n.kill(); f.kill(); f.wait(); print('қайта:',a,b,flush=True)
    assert os.path.exists(o) and frames(o)==b-a,('бөлік шықпады',a,b)
def frames(o):
    r=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',o],capture_output=True,text=True).stdout.strip()
    return int(r) if r.isdigit() else -1
def video():
    """бөліктер 4-тен қатар; дайын бөліктер қайта салынбайды (сахна өзгерсе .matin/<аты>/s*.mp4 өшір)"""
    from concurrent.futures import ThreadPoolExecutor
    n=int(round(D['dur']*D['fps'])); K=int(os.environ.get('SEGS',8)); c=[n*i//K for i in range(K+1)]
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda i:seg(c[i],c[i+1],f'{wd}/s{i}.mp4',150),range(K)))
    open(wd+'/l.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(K)))
def mux():
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',wd+'/l.txt','-i',voice,'-i',wd+'/sfx.wav','-filter_complex','[1:a]aresample=48000,acompressor=threshold=0.04:ratio=2.5:attack=8:release=180:makeup=2,apad,asplit[v][k];[2:a]aresample=48000[s];[s][k]sidechaincompress=threshold=0.02:ratio=6:attack=8:release=220[d];[v][d]amix=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]','-map','0:v','-map','[a]','-c:v','libx264','-preset','fast','-crf','22','-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(D['dur']),'-movflags','+faststart',out],check=True)
{'sfx':sfx,'video':video,'mux':mux}[cmd]()
