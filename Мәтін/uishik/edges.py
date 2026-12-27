# видеоның шеттерінде қара жолақ бар ма: python3 edges.py video.mp4
import subprocess,sys,numpy as np
w,h=270,480;p=subprocess.Popen(["ffmpeg","-v","error","-i",sys.argv[1],"-vf",f"scale={w}:{h}","-f","rawvideo","-pix_fmt","gray","-"],stdout=subprocess.PIPE);n=0;B=[]
while len(b:=p.stdout.read(w*h))==w*h:
    a=np.frombuffer(b,np.uint8).reshape(h,w);e=[a[0],a[-1],a[:,0],a[:,-1]]
    if a.mean()>25 and max((x<12).mean() for x in e)>.03:B.append(n)
    n+=1
r=[]
for i in B:
    if r and i-r[-1][1]<=2:r[-1][1]=i
    else:r.append([i,i])
print([(a,b,round(a/30,2),round(b/30,2)) for a,b in r])
