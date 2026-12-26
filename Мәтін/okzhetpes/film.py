"""Оқжетпес — табиғат ролигі. python3 film.py <кадрлар папкасы> board out.jpg | render out.mp4 mix.wav"""
import sys,os,glob,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1)
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
FD=ROOT+'/.claude/skills/montazh-pro/fonts/Montserrat-'
W,H,FPS=1080,1920,30; REF=140; HIT=7.1
SRC=sorted(glob.glob(sys.argv[1]+'/*.jpg')); N=len(SRC)
GOLD=(255,200,70); WHITE=(255,255,255)
def ease(t,a,b):
    x=np.clip((t-a)/(b-a),0,1); return float(x*x*(3-2*x))
def out(t,a,b): return float(1-(1-np.clip((t-a)/(b-a),0,1))**3)

def ridge(g,near,tol,th=205):
    """Әр бағанда аспан бітетін y: near маңындағы алғашқы тұтас қараңғы нүкте. Табылмаса — near."""
    k=cv2.GaussianBlur(g,(3,3),0); y=np.arange(H)[:,None]
    ok=cv2.erode((k<th).astype(np.uint8),np.ones((14,1),np.uint8),anchor=(0,0))>0
    ok&=(y>near[None]-tol)&(y<near[None]+tol)
    r=np.where(ok.any(0),ok.argmax(0),near).astype(np.float32)
    return cv2.medianBlur(r.reshape(1,-1),5).ravel()
def track():
    """Жағалау нүктелерін кадрдан кадрға ізейді: әр кадр -> REF кадрына қатысты матрица."""
    c=sys.argv[1]+'/track.npz'
    if os.path.exists(c): d=np.load(c); return d['M'],d['r']
    g=[cv2.createCLAHE(3,(8,8)).apply(cv2.resize(cv2.imread(f,0),(540,960))) for f in SRC]
    m=np.zeros((960,540),np.uint8); m[240:535]=255
    step=[np.eye(3)]
    for a,b in zip(g,g[1:]):
        p=cv2.goodFeaturesToTrack(a,500,.01,6,mask=m)
        q,s,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(25,25),maxLevel=3)
        r,s2,_=cv2.calcOpticalFlowPyrLK(b,a,q,None,winSize=(25,25),maxLevel=3)
        ok=(s.ravel()==1)&(np.abs(p-r).max(axis=(1,2))<.7)
        A,_=cv2.estimateAffinePartial2D(p[ok],q[ok],ransacReprojThreshold=1.5)
        step.append(np.vstack([A,[0,0,1]]))
    C=[np.eye(3)]
    for s in step[1:]: C.append(s@C[-1])
    D=np.diag([2,2,1.]); inv=np.linalg.inv(C[REF])
    M=np.array([D@c@inv@np.linalg.inv(D) for c in C])
    r=ridge(cv2.imread(SRC[REF],0),np.full(W,790.),200)
    np.savez(c,M=M,r=r); return M,r
M,RIDGE=track()

def text(parts,size,wt='ExtraBold',shadow=True):
    f=ImageFont.truetype(FD+wt+'.ttf',size); w=int(sum(f.getlength(p) for p,_ in parts)); P=50
    im=Image.new('RGBA',(w+2*P,int(size*1.35)+2*P)); d=ImageDraw.Draw(im); x=P
    for p,c in parts: d.text((x,P),p,font=f,fill=c+(255,)); x+=f.getlength(p)
    a=np.asarray(im).astype(np.float32); rgb=a[...,:3]; al=a[...,3]/255
    if shadow:
        sh=np.clip(cv2.GaussianBlur(al,(0,0),16)*1.1+cv2.GaussianBlur(al,(0,0),4)*.5,0,.8)
        o=al+sh*(1-al); rgb=rgb*(al/np.maximum(o,1e-4))[...,None]; al=o
    return rgb,al
def put(F,sp,x,y,op=1,mask=None):
    rgb,al=sp; h,w=al.shape; x,y=int(round(x)),int(round(y))
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0 or op<=0: return
    s=np.s_[y0-y:y1-y,x0-x:x1-x]; a=al[s]*op
    if mask is not None: a=a*mask[y0:y1,x0:x1]
    a=a[...,None]; F[y0:y1,x0:x1]=F[y0:y1,x0:x1]*(1-a)+rgb[s]*a
def rise(F,sp,cx,y,t,a,b,last=False,refl=True):
    """Жазу судан көтеріледі: төменгі шеті су сызығымен қиылады, толқиды, астында шағылысы бар."""
    if t<a or t>b: return
    rgb,al=sp; h,w=al.shape; k=out(t,a,a+.9); o=1 if last else 1-ease(t,b-.4,b)
    amp=16*(1-k)+1.2; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); dy=(1-k)*(h-60)
    mx=xx+amp*np.sin(yy/13+t*7); my=yy-dy
    r2=cv2.remap(rgb,mx,my,1); a2=cv2.remap(al,mx,my,1,borderValue=0)
    a2*=np.clip((h-42-yy)/10,0,1)
    put(F,(r2,a2),cx-w/2,y,o*min(1,k*2))
    if not refl: return
    ry=2*(h-50)-yy-(h-50)+0; mx=xx+(5+amp)*np.sin(yy/6+t*6)   # шағылыс
    rr=cv2.remap(rgb,mx,ry,1); ra=cv2.remap(al,mx,ry,1,borderValue=0)*np.clip(1-yy/85,0,1)*.32
    put(F,(rr,ra),cx-w/2,y+h-50,o*k)

T1a=text([('Бұл жерде',WHITE)],82,'Bold'); T1b=text([('тас та',GOLD),(' сөйлейді',WHITE)],88)
T2=text([('ОҚЖЕТПЕС',WHITE)],150,'Black',False)
LB=text([('Жұмбақтас',WHITE)],50,'Bold')
T3a=text([('Аңызға',GOLD)],150); T3b=text([('айналған шың',WHITE)],92,'Bold')
T4a=text([('Сен мұнда',WHITE)],92,'Bold'); T4b=text([('болдың ба?',GOLD)],132)
T4c=text([('Бурабай',WHITE)],46,'Bold')
rg=np.random.default_rng(5); NP=150
PX=rg.uniform(20,1060,NP); PY=rg.uniform(1080,1900,NP); PV=rg.uniform(60,210,NP); PH=rg.uniform(0,6.28,NP); PS=rg.uniform(2.4,7,NP); PT=rg.uniform(-.1,3.6,NP)
yG=np.arange(H,dtype=np.float32)[:,None]; xG=np.arange(W,dtype=np.float32)[None]

def zoom(t):
    z=1.03+.05*ease(t,0,3.2)-.03*ease(t,3.2,6.6)+.07*out(t,HIT,HIT+.35)-.05*ease(t,HIT+.35,11)+.05*ease(t,11.2,14.3)
    c=(430,900); return np.array([[z,0,c[0]*(1-z)],[0,z,c[1]*(1-z)],[0,0,1.]])
def frame(i):
    t=i/FPS; Z=zoom(t)
    im0=cv2.imread(SRC[i])
    F=cv2.warpAffine(im0[...,::-1],Z[:2],(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    A=Z@M[i]; sc=np.hypot(A[0,0],A[1,0])
    P=np.stack([np.arange(W),RIDGE,np.ones(W)]); q=(M[i]@P)[:2]
    if t<7.6:
        nr=np.interp(np.arange(W),q[0],q[1]); q=np.stack([np.arange(W),ridge(cv2.cvtColor(im0,cv2.COLOR_BGR2GRAY),nr,45 if t<3.6 else 28,232 if t<3.6 else 205) if t<6.5 else nr])
    q=(Z@np.vstack([q,np.ones(W)]))[:2].T            # тау жотасы осы кадрда
    if t<7.6:
        ry=np.interp(np.arange(W),q[:,0],q[:,1]).astype(np.float32)
        sky=np.clip((ry[None]-yG)/3+.5,0,1)
        nd=.95*(1-ease(t,6.3,7.5)); g=np.clip(1-yG/950,0,1)**.8
        m=sky*g*nd                                                           # ашық аспанға көк градиент
        F*=1-m[...,None]*np.array([.82,.60,.36],np.float32)
        if t>3.7:                                                            # тау артындағы атау
            k=out(t,3.8,4.9); px,py=(A@[300,RIDGE[260:340].min(),1])[:2]
            put(F,T2,540-T2[1].shape[1]/2,py-222+(1-k)*190,min(1,k*1.5)*(1-ease(t,6.75,7.15)),sky)
    G=np.zeros((H,W,3),np.float32)                                           # жарық қабаты
    if 3.1<t<7.6:                                                            # сұлбаны сызатын жарық
        n=int(W*ease(t,3.15,4.9)); o=(1-ease(t,6.9,7.5))
        if n>3:
            pts=q[:n].astype(np.float32); L=np.zeros((H,W),np.uint8)
            cv2.polylines(L,[np.round(pts*8).astype(np.int32)],False,255,4,cv2.LINE_AA,3)
            L=L.astype(np.float32)/255; bl=cv2.GaussianBlur(cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),4)
            gl=cv2.resize(bl,(W,H))
            a=(L*o)[...,None]; F=F*(1-a)+np.array([255,214,110],np.float32)*a
            G+=gl[...,None]*np.array([255,170,50],np.float32)*1.3*o
            if t<5:
                hx,hy=q[min(n,W-1)]; G+=np.exp(-((xG-hx)**2+(yG-hy)**2)/900)[...,None]*np.array([255,225,150],np.float32)*(1-ease(t,4.7,5))
    if 4.9<t<7.2:                                                            # Жұмбақтас белгісі
        k=out(t,5,5.45); o=min(1,k*1.4)*(1-ease(t,6.8,7.15)); x,y=(A@[768,940,1])[:2]; ty=y-240
        ov=F.copy(); cv2.line(ov,(int(x),int(y)),(int(x),int(y-170*k)),(255,255,255),4,cv2.LINE_AA)
        cv2.circle(ov,(int(x),int(y)),11,GOLD,-1,cv2.LINE_AA); cv2.circle(ov,(int(x),int(y)),int(16+14*((t*1.4)%1)),(255,255,255),2,cv2.LINE_AA)
        F=F*(1-o)+ov*o; h,w=LB[1].shape; put(F,LB,min(x-w/2,1040-w),ty-h/2+30*(1-k)+4,o)
    if t>HIT-.05:                                                            # соққы: жарқ + сақина
        u=t-HIT; G+=80*np.exp(-max(u,0)*6)*(u>=0)
        if 0<=u<1.3:
            x,y=(A@[300,RIDGE[300],1])[:2]; R=80+1250*out(u,0,1.3); d=np.hypot(xG-x,yG-y)
            G+=(np.exp(-((d-R)/26)**2)*(1-u/1.3)**1.5)[...,None]*np.array([255,190,90],np.float32)*.8
        for j in range(NP):                                                  # ұшқындар
            v=u-PT[j]
            if v<0: continue
            v%=4.; px=PX[j]+24*np.sin(v*1.6+PH[j]); py=PY[j]-PV[j]*v*1.7
            br=np.sin(np.pi*v/4)*(.6+.4*np.sin(t*7+PH[j])); s=PS[j]; r=int(s*7)
            x0,y0=int(px),int(py)
            if br<=0 or x0-r<0 or y0-r<0 or x0+r>=W or y0+r>=H: continue
            e=np.mgrid[-r:r+1,-r:r+1].astype(np.float32); d2=e[0]**2+e[1]**2
            k=np.exp(-d2/(s*s))+.28*np.exp(-d2/(s*s*9))
            G[y0-r:y0+r+1,x0-r:x0+r+1]+=k[...,None]*np.array([255,205,110],np.float32)*br*1.25
    F=255-(255-np.clip(F,0,255))*(1-np.clip(G/255,0,1))
    dk=max(ease(t,.2,.9)*(1-ease(t,2.9,3.3)),ease(t,7.5,8.2))                # жазу астын сәл қарайту
    if dk>0: F*=1-.42*dk*np.exp(-((yG-1310)/190)**2)[...,None]
    cx=490
    rise(F,T1a,cx,1130,t,.35,3.2,refl=False); rise(F,T1b,cx,1245,t,.65,3.2)
    rise(F,T3a,cx,1090,t,7.7,11.2,refl=False); rise(F,T3b,cx,1275,t,8.0,11.2)
    rise(F,T4a,cx,1085,t,11.35,99,True,False); rise(F,T4b,cx,1185,t,11.65,99,True)
    if t>12.3:
        o=ease(t,12.3,12.8); h,w=T4c[1].shape; x=cx+14; y=1455
        put(F,T4c,x-w/2+8,y-h/2,o); ov=F.copy(); X=int(x-w/2+34); Y=y-6
        cv2.circle(ov,(X,Y),15,GOLD,-1,cv2.LINE_AA); cv2.fillPoly(ov,[np.array([[X-13,Y+7],[X+13,Y+7],[X,Y+30]])],GOLD,cv2.LINE_AA); cv2.circle(ov,(X,Y),6,(40,40,40),-1,cv2.LINE_AA)
        F=F*(1-o)+ov*o
    F+=np.random.default_rng(i).normal(0,1.1,(H,W,1))
    return np.clip(F,0,255).astype(np.uint8)
def raw(i): return frame(i).tobytes()

if __name__=='__main__':
    if sys.argv[2]=='board':
        B=[(1.8,'Жазу судан шығады'),(3.9,'Жарық тауды сызады'),(5.0,'Атау тау артынан шықты'),(6.2,'Жұмбақтас белгісі'),(7.35,'СОҚҚЫ: аспан қараяды'),(9.6,'Ұшқындар + жазу'),(11.9,'Соңғы сұрақ шығады'),(13.6,'Соңы')]
        with ProcessPoolExecutor(4) as e: fs=list(e.map(frame,[int(t*FPS) for t,_ in B]))
        w,h=500,889; im=Image.new('RGB',(4*w+100,2*(h+90)+20),(20,24,34)); d=ImageDraw.Draw(im); f=ImageFont.truetype(FD+'Bold.ttf',32)
        for j,(x,(t,s)) in enumerate(zip(fs,B)):
            X,Y=20+(j%4)*(w+20),20+(j//4)*(h+90); im.paste(Image.fromarray(x).resize((w,h),3),(X,Y))
            d.text((X,Y+h+8),'%.0f с'%t if t!=7.35 else '7 с',font=f,fill=GOLD); d.text((X+70,Y+h+10),s,font=ImageFont.truetype(FD+'Medium.ttf',29),fill=WHITE)
        im.save(sys.argv[3],quality=90)
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',sys.argv[4],'-c:v','libx264','-preset','medium','-crf','18','-maxrate','20M','-bufsize','30M','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[3]],stdin=subprocess.PIPE)
        with ProcessPoolExecutor(4) as e:
            for k in range(0,N,16):
                for b in e.map(raw,range(k,min(N,k+16))): p.stdin.write(b)
        p.stdin.close(); sys.exit(p.wait())
