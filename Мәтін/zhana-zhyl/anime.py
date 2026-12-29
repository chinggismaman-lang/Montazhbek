"""«Есікті кім қақты?» — аниме суреттерден тірі видео (2.5D камера, қар, жарық, субтитр).
python3 anime.py audio|board|cover|render"""
import sys, os, subprocess, wave
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from concurrent.futures import ProcessPoolExecutor
H0=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H0))
SRC=R+'/Бастапқы/zhana-zhyl/'; WD=R+'/.matin/zhana-zhyl/'; os.makedirs(WD,exist_ok=True)
SFX=R+'/sfx/'; FT=R+'/.claude/skills/montazh-pro/fonts/Montserrat-%s.ttf'
W,H,FPS,DUR=1080,1920,30,35.2; SW,SH=1449,2576
LEAD,CUT0,CUT1=.9,11.95,15.22
def m(t): return t+LEAD-(CUT1-CUT0 if t>CUT0 else 0)
# бастау, (фокус x,y,zoom) басы -> соңы, қозғалыс ұзақтығы
SC=[(0,(.55,.40,1.06),(.62,.34,1.30),6),(5.75,(.5,.5,1.05),(.72,.48,1.38),3.2),(8.7,(.40,.22,1.7),(.45,.58,1.15),3.4),
    (12.8,(.5,.5,1.08),(.66,.50,1.75),5.2),(18.1,(.27,.70,1.8),(.5,.46,1.06),3.6),(23.2,(.77,.36,2.0),(.5,.45,1.06),3.0),(27.45,(.30,.41,1.9),(.5,.44,1.06),4.0)]
XF=.4
SUB=[("Жаңа жылға",.84,1.98),("бір минут қалғанда",1.98,3.1),("*есік қағылды*",3.1,4.5),("Аружан есікті ашты",5.12,6.42),("*Ешкім жоқ*",6.42,7.5),
 ("Қарда іздер жатыр",8.04,9.45),("Бәрі *үйге кірген*",9.45,10.65),("*Шыққан із жоқ*",10.65,11.94),("Бұрылып қараса,",15.32,16.2),("дастарқанда",16.2,17.0),
 ("*екінші кесе* тұр",17.0,18.2),("Шайы *әлі ыстық*",18.7,20.5),("Орындықта",20.6,21.3),("әжесінің *ақ шәлісі*",21.3,23.1),("Әжесі былтыр қыста",23.4,24.56),
 ("*қайтыс болған*",24.56,25.62),("Сағат *он екіні* соқты",25.8,27.4),("Құлағына таныс дауыс",27.8,29.0),("*сыбырлады:*",29.0,29.95),
 ("«Жаңа жылың",30.5,31.28),("құтты болсын,",31.28,32.08),("*құлыным*»",32.08,33.3)]
WIN={1:[[(0,370),(100,385),(100,985),(0,985)]],2:[[(662,385),(905,375),(905,1660),(690,1660)]],3:[[(100,0),(775,0),(725,1150),(790,1310),(270,1310),(215,1380)]],
 4:[[(0,370),(98,385),(98,980),(0,980)]],5:[[(0,370),(98,385),(98,980),(0,980)]],6:[[(0,300),(385,370),(395,1390),(0,1410)]],7:[[(185,0),(975,0),(975,290),(185,290)]]}
HANDLE="@soiqan_bloger"; END=["Сағынған","адамыңыздың","атын жазыңыз"]; TITLE=["ЕСІКТІ","КІМ ҚАҚТЫ?"]
GOLD=(255,205,95)
def ease(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def imr(i): return cv2.imdecode(np.fromfile(SRC+'%d.jpg'%i,np.uint8),1)
def depth(i):
    f=WD+'d%d.npy'%i
    if not os.path.exists(f):
        import onnxruntime as ort
        s=ort.InferenceSession(os.environ['DEPTH']); x=cv2.resize(imr(i),(294,518))[:,:,::-1]/255.
        x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('float32')
        d=s.run(None,{s.get_inputs()[0].name:x})[0][0]; d=(d-d.min())/(d.max()-d.min())
        d=cv2.dilate(d,np.ones((7,7))); np.save(f,cv2.GaussianBlur(d,(0,0),5).astype('float32'))
    return np.load(f)
class Scene:
    def __init__(s,i):
        s.i=i; s.im=imr(i); s.t0,s.a,s.b,s.d=SC[i-1]; s.z=cv2.resize(depth(i),(SW,SH))
        k=SW/1125.; mk=np.zeros((SH,SW),np.uint8)
        for p in WIN[i]: cv2.fillPoly(mk,[(np.array(p)*k).astype(int)],255)
        if i==2: mk[s.z>.45]=0
        s.win=mk; f=s.im.astype(int); warm=((f[...,2]>205)&(f[...,2]-f[...,0]>45)&(f[...,1]>140)).astype(np.uint8)*255
        if i in(3,): warm[:]=0
        if i in(5,7): # тек шырша мен отшашу: бет пен жемпірге тимейді
            keep=np.zeros_like(warm); r=[(0,400,470,1180)] if i==5 else [(140,560,325,1300),(640,100,1000,560)]
            for x0,y0,x1,y1 in r: keep[int(y0*k):int(y1*k),int(x0*k):int(x1*k)]=255
            warm&=keep
        if i==1: warm[:, int(360*k):]=0
        if i==2: warm[:, int(265*k):]=0
        if i==4: warm[int(1160*k):]=0
        if i==6: warm[:, int(395*k):]=0
        rg=np.random.default_rng(i); ph=cv2.resize(rg.random((46,26)).astype('float32'),(SW//2,SH//2),interpolation=cv2.INTER_NEAREST)
        lay=cv2.resize(cv2.bitwise_and(s.im,s.im,mask=warm),(SW//2,SH//2)); s.gl=[]
        for q in range(3):
            l=lay*((ph>=q/3)&(ph<(q+1)/3))[...,None]
            s.gl.append(np.clip(cv2.GaussianBlur(l,(0,0),3)*.7+cv2.GaussianBlur(l,(0,0),14)*1.6,0,255).astype(np.uint8))
        s.sn=rg.random((520 if i in(2,3) else 330,5))
        s.x,s.y=np.meshgrid(np.arange(W,dtype='float32'),np.arange(H,dtype='float32'))
    def __call__(s,t):
        u=t-s.t0; im=s.im.copy()
        add=np.zeros((SH//2,SW//2,3),np.uint8)
        for q,g in enumerate(s.gl):
            a=.45+.45*np.sin(u*(2.1+.7*q)+q*2.1)*(1.25 if s.i==6 else 1); add=cv2.add(add,cv2.convertScaleAbs(g,alpha=max(0,a)*.6))
        im=cv2.add(im,cv2.resize(add,(SW,SH)))
        sn=np.zeros((SH,SW),np.uint8)
        for x,y,z,p,q in s.sn:
            yy=(y+u*(.05+.09*z))%1; xx=(x+.012*np.sin(u*1.3+p*6.3)+u*.008)%1
            cv2.circle(sn,(int(xx*SW*8),int(yy*SH*8)),int((1.6+4*z*z)*8),int(110+120*q),-1,cv2.LINE_AA,3)
        sn=cv2.bitwise_and(sn,s.win); sn=cv2.GaussianBlur(sn,(0,0),1.2); im=cv2.add(im,cv2.merge([sn,sn,cv2.convertScaleAbs(sn,alpha=.92)]))
        e=ease(u/s.d); drift=max(0,u-s.d)*.008
        fx,fy,z=[a+(b-a)*e for a,b in zip(s.a,s.b)]; z=(s.a[2]*(s.b[2]/s.a[2])**e)*(1+drift)
        w=1/z; fx=np.clip(fx,w/2+.012,1-w/2-.012); fy=np.clip(fy,w/2+.012,1-w/2-.012); sc=SW/W/z
        mx=(s.x-W/2)*sc+fx*SW; my=(s.y-H/2)*sc+fy*SH
        dd=cv2.remap(s.z,mx.astype('float32'),my.astype('float32'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)-.45
        mx-=dd*22*np.sin(u*.75-.9); my-=dd*12*np.cos(u*.6); mx-=dd*(mx-SW/2)*.05*(e-.3)
        if s.i==4:
            k=SW/1125.; g=np.exp(-((mx-735*k)/(95*k))**4)*np.clip((900*k-my)/(120*k),0,1)*np.clip((my-520*k)/(100*k),0,1)
            mx+=g*11*np.sin(my/52+u*2.6)
        return cv2.remap(im,mx.astype('float32'),my.astype('float32'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
yy,xx=np.mgrid[0:H,0:W].astype('float32')
VIG=(1-.34*np.clip((((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.66))**2),0,1.3))
VIG*=1-.32*np.exp(-((yy-1395)/170)**2); VIG=np.repeat(VIG[...,None],3,2)
def text(lines,size,cy,weight='ExtraBold',alpha=255,lh=1.2,glow=True,cx=W//2):
    f=ImageFont.truetype(FT%weight,size); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); boxes=[]
    y=cy-size*lh*(len(lines)-1)/2
    for ln in lines:
        x=cx-d.textlength(ln.replace('*',''),font=f)/2; assert x>50,ln
        for j,p in enumerate(ln.split('*')):
            d.text((x,y),p,font=f,fill=(GOLD if j%2 else (255,255,255))+(255,),anchor='lm'); x+=d.textlength(p,font=f)
        y+=size*lh
    if glow:
        a=L.split()[3]; sh=Image.new('RGBA',(W,H),(4,8,24,0)); q=a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(7)); sh.putalpha(q.point(lambda v:min(255,int(v*1.3)))); L=Image.alpha_composite(sh,L)
    o=np.array(L).astype('float32'); o[...,3]*=alpha/255.; return o
def over(im,o,a=1.,dy=0):
    r=np.nonzero(o[...,3].max(1))[0]; y0,y1=r[0],r[-1]+1; al=o[y0:y1,:,3:]/255.*a; Y=slice(y0+dy,y1+dy)
    im[Y]=(im[Y]*(1-al)+o[y0:y1,:,2::-1]*al).astype(np.uint8)
C={}
def frame(t):
    n=max(i for i in range(7) if SC[i][0]<=t)
    if n not in C: C[n]=Scene(n+1)
    im=C[n](t); u=t-SC[n][0]
    if u<XF and n:
        if n-1 not in C: C[n-1]=Scene(n)
        im=cv2.addWeighted(im,ease(u/XF),C[n-1](t),1-ease(u/XF),0)
    v=(im*VIG)
    for t0,p in ((23.45,.22),):
        if 0<t-t0<1.2: v=v*(1+p*np.exp(-(t-t0)*3))
    e=ease((t-31.1)/.7)
    if e>0: v*=1-e*(.62*np.exp(-((yy-1270)/330)**4))[...,None]
    im=np.clip(v,0,255).astype(np.uint8)
    if 'h' not in C:
        C['h']=text([HANDLE],34,250,'Bold',165); C['e']=[text([x],92,1130+i*118) for i,x in enumerate([END[0],END[1],'*'+END[2]+'*'])]
    over(im,C['h'])
    for i,(s,a,b) in enumerate(SUB):
        a,b=m(a),m(b)
        if a<=t<b:
            if ('s',i) not in C: C['s',i]=text([s],74 if len(s)<21 else 66,1395)
            q=ease((t-a)/.14); over(im,C['s',i],q,int(14*(1-q)))
    for i,o in enumerate(C['e']):
        q=ease((t-31.1-.3*i)/.45)
        if q>0: over(im,o,q,int(24*(1-q)))
    if t<.35: im=(im*ease((t+.12)/.47)).astype(np.uint8)
    if t>DUR-.5: im=(im*np.clip((DUR-t)/.5,0,1)).astype(np.uint8)
    return im
def seg(a):
    k,f0,f1=a; cv2.setNumThreads(1); o=WD+'s%d.mp4'%k
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(frame(f/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0; return o
# ---------------- дыбыс
def load(id):
    sys.path.insert(0,SFX); import kit; return kit._load(id)
def audio(voice):
    sr=48000; N=int(DUR*sr)
    def rd(args):
        r=subprocess.run(['ffmpeg','-loglevel','error']+args+['-f','f32le','-ar',str(sr),'-ac','2','-'],capture_output=True,check=True).stdout
        x=np.frombuffer(r,'<f4').reshape(-1,2).copy(); return np.vstack([x,np.zeros((max(0,N-len(x)),2))])[:N]
    a=WD+'v.wav'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',voice,'-filter_complex',
     f'[0]highpass=f=75,afftdn=nr=10:nf=-52,asplit[a][b];[a]atrim=0:{CUT0},afade=t=out:st={CUT0-.05}:d=0.05[x];[b]atrim={CUT1},asetpts=PTS-STARTPTS,afade=t=in:d=0.05[y];[x][y]concat=n=2:v=0:a=1,equalizer=f=3500:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,adelay={int(LEAD*1000)}:all=1,loudnorm=I=-16:TP=-2:LRA=8','-ar',str(sr),'-ac','1',a],check=True)
    v=rd(['-i',a]); t=np.arange(N)/sr
    # әженің сөзіне жаңғырық
    g=np.interp(t,[27.9,28.05,33,33.1],[0,1,1,0]); L=int(2*sr); rg=np.random.default_rng(3); wet=np.zeros((N,2))
    for c in(0,1):
        ir=rg.normal(size=L)*np.exp(-np.arange(L)/sr*3.2); ir=np.convolve(ir,np.ones(6)/6,'same'); ir/=np.sqrt((ir**2).sum()); n=N+L
        wet[:,c]=np.fft.irfft(np.fft.rfft(v[:,c]*g,n)*np.fft.rfft(ir,n),n)[:N]
    env=np.convolve(np.abs(v[:,0])[::48],np.ones(250)/250,'same'); duck=1-.45*np.clip(np.repeat(env,48)[:N]/.04,0,1)
    mu=rd(['-i',SRC+'music.mp3'])*.42*duck[:,None]; fx=np.zeros((N,2))
    def put(x,sy,t0,vol):
        a=int(t0*sr)-sy; o=max(0,-a); x=x[o:]; a=max(a,0); e=min(N,a+len(x)); fx[a:e]+=(x[:e-a]/np.abs(x).max()*vol)[:,None]
    for id,t0,vo in [('impact-medium-firm',.12,.5),('impact-medium-firm',.40,.42),('impact-medium-firm',.68,.55),('mechanical-latch-heavy',5.72,.28),
                     ('shimmer-long-soft',m(21.9),.10),('reverse-whoosh-long-soft',27.5,.10),('shimmer-long-soft',28.9,.12),('time-clock',22.7,.0)]:
        if vo: put(*load(id),t0,vo)
    x=np.arange(int(4*sr))/sr; bong=sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*d) for f,a,d in((196,1,1.1),(392.8,.6,1.6),(471,.45,2),(588,.3,2.6),(786,.2,3.5),(1180,.1,6)))*np.minimum(x/.003,1)
    for t0,vo in((23.3,.20),(25.05,.15),(26.8,.10)): put(bong,0,t0,vo)
    o=v+.38*wet+mu+fx
    with wave.open(WD+'mix.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',WD+'mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-b:a','192k',WD+'mix.m4a'],check=True)
def cover():
    s=Scene(3); s.t0=0; s.a=s.b=(.47,.47,1.03); im=s(5.); v=im*VIG*(1-.55*np.exp(-((yy-440)/260)**4))[...,None]; im=np.clip(v,0,255).astype(np.uint8)
    f=ImageFont.truetype(FT%'Black',10)
    over(im,text([TITLE[0]],170,400,'Black')); over(im,text(['*'+TITLE[1]+'*'],132,560,'Black')); over(im,text([HANDLE],36,1600,'Bold',200)); return im
if __name__=='__main__':
    c=sys.argv[1]
    if c=='audio': audio(sys.argv[2])
    if c=='cover': Image.fromarray(cover()[:,:,::-1]).save(sys.argv[2],quality=93)
    if c=='board':
        T=[1.0,4.6,8.1,9.6,12.2,13.6,17.2,18.9,22.6,24.0,26.4,28.6,30.0,33.3]; lab=os.environ.get('LAB')
        for i in range(1,8): depth(i)
        with ProcessPoolExecutor(4) as ex: fr=list(ex.map(frame,T))
        w,h=400,711; G=Image.new('RGB',(5*w+60,3*(h+62)+20),(16,18,30)); d=ImageDraw.Draw(G); f=ImageFont.truetype(FT%'Bold',26)
        fr.append(cover()); 
        for k,x in enumerate(fr):
            X=10+(k%5)*(w+10);Y=10+(k//5)*(h+62); G.paste(Image.fromarray(x[:,:,::-1]).resize((w,h),Image.LANCZOS),(X,Y+44)); d.text((X+4,Y+6),'ОБЛОЖКА' if k==len(T) else '%d) %.0f-секунд'%(k+1,T[k]),font=f,fill=GOLD)
        G.save(sys.argv[2],quality=90)
    if c=='render':
        n=int(DUR*FPS); q=24; b=np.linspace(0,n,q+1).astype(int)
        with ProcessPoolExecutor(4) as ex: fs=list(ex.map(seg,[(i,b[i],b[i+1]) for i in range(q)]))
        open(WD+'l.txt','w').write(''.join("file '%s'\n"%x for x in fs))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',WD+'l.txt','-i',WD+'mix.m4a','-c','copy','-t',str(DUR),'-movflags','+faststart',sys.argv[2]],check=True)
