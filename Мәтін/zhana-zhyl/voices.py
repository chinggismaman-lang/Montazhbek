import sys,wave,subprocess,difflib,re,numpy as np
from piper import PiperVoice,SynthesisConfig
from faster_whisper import WhisperModel
import os
name,spk,speed,pitch=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
T=["Қымбатты достар!","Міне, ақ қарын шашып, Жаңа жыл да келіп жетті!","Балалардың күлкісі сыңғырлап, армандары орындалсын!","Жаңа жыл құтты болсын!"]
d=os.path.expanduser('~/.cache/matin-piper/kk_KZ-issai-high.onnx');v=PiperVoice.load(d)
W=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=1)
n=lambda s:re.sub(r'\W','',s.lower())
def f0sd(x,sr):
    o=[];h=int(.04*sr)
    for i in range(0,len(x)-h,h//2):
        f=x[i:i+h]
        if np.sqrt((f**2).mean())<.03:continue
        a=np.correlate(f,f,'full')[h-1:];lo,hi=int(sr/420),int(sr/85);k=lo+a[lo:hi].argmax()
        if a[k]>.5*a[0]:o.append(12*np.log2(sr/k/100))
    o=np.array(o);return np.percentile(o,85)-np.percentile(o,15)
out=[]
for i,t in enumerate(T):
    best=None
    for k in range(3):
        f=f'.matin/dv/{name}_{i}_{k}'
        with wave.open(f+'.wav','wb') as w: v.synthesize_wav(t,w,syn_config=SynthesisConfig(speaker_id=spk,length_scale=1/speed,noise_scale=.8,noise_w_scale=.9))
        subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.wav','-af',f'rubberband=pitch={pitch}:formant=preserved,highpass=f=80,treble=g=2.5:f=5000','-ar','48000','-ac','1',f+'p.wav'],check=True)
        r=lambda sr:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'p.wav','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
        x=r(16000);h=''.join(s.text for s in W.transcribe(x,language='kk',beam_size=1)[0])
        q=difflib.SequenceMatcher(None,n(t),n(h)).ratio();s=f0sd(x,16000);sc=q*10+min(s,12)*.25
        if best is None or sc>best[0]:best=(sc,q,s,r(48000),h)
    print(name,i,'анықтығы %.2f тон ауқымы %.1f'%best[1:3],best[4]);out+=[best[3],np.zeros(19000,np.float32)]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-b:a','160k',f'Раскадровка/дауыс_{name}.mp3'],input=np.concatenate(out).tobytes(),check=True)
