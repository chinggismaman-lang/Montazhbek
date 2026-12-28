# YouTube фильмінің толық дыбысы: тарау карталары + бөлімдердің дайын миксі
from mix import *
import json
Y=f"{R}/.matin/youtube";sil=f"{Y}/sil.wav"
subprocess.run(["ffmpeg","-v","error","-y","-f","lavfi","-i","anullsrc=r=44100:cl=mono","-t","1",sil],check=True)
import mix as mx
class C(Mix):
    def __init__(s,d):s.D=d;s.N=int(d*SR);s.mus=np.zeros(s.N+SR*8);s.fx=np.zeros(s.N+SR*8);s.V=np.zeros(len(s.mus));s.c={};s.used=[]
rd=lambda p:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","2","-ar","48000","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
out=[]
for e in range(1,6):
    j=json.loads(subprocess.check_output(["node","wide_render.js","shots"],env={**os.environ,"EP":str(e)}));a=round(j["intro"]*30)/30;b=round(j["cut"]*30)/30
    m=C(a);m.M("lovely-piano-song",0,a,0,7,.05,.7);m.S("shimmer-medium-soft",.35,.4);m.S("foley-wood-touch",.2,.45)
    for i in range(e if e>1 else 1):m.S("pop-small-in",(.45+i*.1) if e>1 else .65,.25)
    m.out(f"{Y}/c{e}.wav",music_db=-14);x=rd(f"{Y}/c{e}.wav")
    y=rd(f"{R}/.matin/uishik{'' if e==1 else e}/mix.wav" if e<5 else f"{Y}/mix5.wav")
    fit=lambda z,d:np.pad(z,((0,max(0,round(d*48000)-len(z))),(0,0)))[:round(d*48000)]
    x=fit(x,a);y=fit(y,b);k=int(.5*48000)
    if e<5:y[-k:]*=np.linspace(1,0,k)[:,None]
    out+=[x,y]
z=np.concatenate(out);print("\nұзақтығы",len(z)/48000)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","2","-i","-",f"{Y}/film.wav"],input=z.astype(np.float32).tobytes(),check=True)
