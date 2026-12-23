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
def sfx():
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
    x=mix[:L]; x=np.tanh(x*1.1); x[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))
    with wave.open(wd+'/sfx.wav','wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((x*.9*32767).astype(np.int16).tobytes())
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
