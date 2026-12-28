# қара жиек пен қара кадрды іздеу: wide_check.py файл
import subprocess,sys,numpy as np
w,h=192,108;p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE);i=0;bad=[]
while len(b:=p.stdout.read(w*h))==w*h:
    a=np.frombuffer(b,np.uint8).reshape(h,w);m=a.mean()
    s=[n for n,e in(('сол',a[:,:3]),('оң',a[:,-3:]),('үст',a[:3]),('аст',a[-3:])) if e.mean()<6]
    if s and m>25:bad.append((round(i/30,2),s))
    if m<4:bad.append((round(i/30,2),['қара']))
    i+=1
r=[]
for t,s in bad:
    if r and r[-1][2]==s and t-r[-1][1]<.1:r[-1][1]=t
    else:r.append([t,t,s])
print(sys.argv[1],i,r)
