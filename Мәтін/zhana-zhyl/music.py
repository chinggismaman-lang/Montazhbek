import numpy as np, wave, sys
from numpy.fft import rfft, irfft
BAR=27.6/7; C=27.6; sr=44100; T=38; N=sr*T; rng=np.random.default_rng(7)
dry=np.zeros(N); pad=np.zeros(N)
f0=lambda m:440*2**((m-69)/12)
def note(t,m,v=.5,d=5):
    n=int(d*sr); x=np.arange(n)/sr; f=f0(m); y=0
    for k in range(1,11):
        fk=f*k*np.sqrt(1+3e-4*k*k)
        if fk<9000: y=y+np.sin(2*np.pi*fk*x+rng.random()*.3)*np.exp(-x*(.55+.33*k)*(f/260)**.5)/k**(2.1-.5*v)
    y*=np.minimum(x/.006,1)*np.minimum((d-x)/.3,1)*v
    a=int((t+rng.normal(0,.008))*sr); a=max(a,0); e=min(N,a+n); dry[a:e]+=y[:e-a]
def chord(t,ms,d,v):
    n=int((d+2)*sr); x=np.arange(n)/sr
    env=np.clip(x/1.8,0,1)**2*np.clip((d+2-x)/2,0,1)
    y=sum(np.sin(2*np.pi*f0(m)*x*c+p)+.25*np.sin(4*np.pi*f0(m)*x*c) for m in ms for c,p in((.998,0),(1.002,2)))
    a=int(t*sr); e=min(N,a+n); pad[a:e]+=(y*env*v)[:e-a]
# Am F Dm E | Am F | (12-de) C G Am F C
prog=[([45,52,57,60],[76,72]),([41,48,57,60],[77,76]),([38,45,53,57],[74,69]),([40,47,56,59],[71,68]),
      ([45,52,57,60],[72,76]),([41,48,53,57],[81,76]),([40,47,56,59],[80,83])]
for i,(b,m) in enumerate(prog):
    t=i*BAR; chord(t,b[1:],4,.012+.002*i)
    note(t,b[0],.5,7)
    for j,k in enumerate((1,2,3,2,1)): note(t+BAR/6*(j+1),b[k],.2+.015*i)
    note(t+.67,m[0]+0,.34+.02*i); note(t+2.67,m[1],.3+.02*i)
for i,(b,m) in enumerate([([36,48,55,64],[79,76]),([41,48,57,60],[81,79]),([36,43,55,64],[84,88])]):
    t=C+i*2.6; chord(t,b[1:],3.2 if i<2 else 4,.026)
    note(t,b[0],.6,7)
    for j,k in enumerate((1,2,3)): note(t+.53*(j+1),b[k],.3)
    note(t+.53,m[0],.45); note(t+1.9,m[1],.4)
# жаңғырық, жел
def conv(a,b): n=len(a)+len(b); return irfft(rfft(a,n)*rfft(b,n),n)[:N]
L=int(2.8*sr); x=np.arange(L)/sr; out=[]
F=np.fft.rfftfreq(N,1/sr); shape=np.exp(-((np.log(F+1)-np.log(420))/.45)**2)
tt=np.arange(N)/sr; gust=.55+.3*np.sin(2*np.pi*tt/9)+.15*np.sin(2*np.pi*tt/3.7+1)
gust*=np.interp(tt,[0,.5,23,28,38],[.6,1,1,.3,.2])
for ch in (0,1):
    ir=rng.normal(size=L)*np.exp(-x*2.3); ir=np.convolve(ir,np.ones(8)/8,'same'); ir/=np.sqrt((ir**2).sum())
    w=irfft(rfft(rng.normal(size=N))*shape,N); w/=w.std()
    s=dry+pad; out.append(s+.42*conv(s,ir)+w*gust*.018)
o=np.array(out); o*=np.interp(tt,[0,.2,33.6,35.4],[.5,1,1,0]); o*=.8/abs(o).max()
print('peak',abs(o).max(),'rms per 4s',[round(20*np.log10(o[:,i*4*sr:(i+1)*4*sr].std()+1e-9),1) for i in range(9)])
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o.T*32767).astype('<i2').tobytes())
