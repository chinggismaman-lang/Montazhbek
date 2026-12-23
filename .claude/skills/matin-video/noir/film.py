#!/usr/bin/env python3
"""Бес бөлімнен көлденең фильм (YouTube 1920x1080). python3 film.py render | join <out.mp4>
render: әр бөлімді WIDE=1 режимінде .matin/yt-*/ ішіне салады (дайыны қайталанбайды); join: үзінді + атауы + тараулар + соңы."""
import sys,json,os,subprocess,wave,re
import numpy as np
E=['bes-zhasar-tynshy-1','satqyn-kim-2','tuzaq-kimge-3','qolga-tustin-4','nol-metr-5']; CUT=[65.2,65.2,63.13,50.7,51.33]
here=os.path.dirname(os.path.abspath(__file__)); W='.matin/yt'; os.makedirs(W,exist_ok=True); SR=48000; FPS=30
def render():
    env={**os.environ,'WIDE':'1'}
    J=[('anonim-film',None)]+list(zip(E,CUT))
    for e,c in J:
        d=json.load(open(f'Мәтін/{e}.words.json')); d['dur']=c or d['dur']; p=f'{W}/yt-{e}.words.json'; json.dump(d,open(p,'w'))
        if not c: subprocess.run([sys.executable,here+'/render.py','sfx',p,'x','x'],check=True)
        subprocess.run([sys.executable,here+'/render.py','video',p,'x','x'],check=True,env={**env,'SEGS':str(max(4,int(d['dur']/4)))}); print('дайын:',e,flush=True)
def pcm(f,a,d):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).copy()
def join(out):
    F='yt-anonim-film'; ep=[f'yt-{e}' for e in E]
    # (көз, басы, соңы, дыбыс көзі)
    P=[(ep[0],62.98,CUT[0],0),(ep[3],48.32,CUT[3],3),(F,0,4.2,None)]
    for i in range(5): P+=[(F,4.2+i*2.8,7+i*2.8,None),(ep[i],0,CUT[i],i)]
    P.append((F,18.2,30.2,None))
    fr=[(round(a*FPS),round(b*FPS)) for _,a,b,_ in P]; tot=sum(b-a for a,b in fr); mix=np.zeros((tot*SR//FPS+SR,2),np.float32); pos=0; ch=[]
    for (src,_,_,ai),(a,b) in zip(P,fr):
        if ai is None: x=pcm(f'.matin/{F}/sfx.wav',a/FPS,(b-a)/FPS)*1.15; tail=0
        else: x=pcm(f'Дайын/{E[ai]}_v1.mp4',a/FPS,(b-a)/FPS+.3); tail=int(.3*SR)
        k=int(.02*SR) if a else 1; x[:k]*=np.linspace(0,1,k)[:,None]
        if tail: x[-tail:]*=np.linspace(1,0,tail)[:,None]
        p=pos*SR//FPS; x=x[:len(mix)-p]; mix[p:p+len(x)]+=x; ch.append((pos/FPS,src,a)); pos+=b-a
    mix=mix[:tot*SR//FPS]; mix[-SR:]*=np.linspace(1,0,SR)[:,None]
    with wave.open(W+'/a.wav','wb') as f: f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
    inp=[];fc=''
    for i,((src,*_),(a,b)) in enumerate(zip(P,fr)):
        inp+=['-f','concat','-i',f'.matin/{src}/l.txt']; fc+=f'[{i}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}];'
    n=len(P); fc+=''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[v];[{n}:a]alimiter=limit=.84:level=0[a]'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-i',W+'/a.wav','-filter_complex',fc,'-map','[v]','-map','[a]','-r',str(FPS),'-c:v','libx264','-preset','medium','-crf','19','-maxrate','2050k','-bufsize','6000k','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
    for t,s,a in ch: print(f'{int(t)//60}:{int(t)%60:02d}',s,a)
{'render':render,'join':lambda:join(sys.argv[2])}[sys.argv[1]]()
