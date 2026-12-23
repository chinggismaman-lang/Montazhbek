"""Аяз ата дауысы: мақұлданған үлгі + жетіспейтін екі сөйлем -> scene00..05.wav, timeline.json"""
import sys,os,json,wave,subprocess,re,difflib,shutil,numpy as np
sys.path.insert(0,'.claude/skills/montazh-kz/scripts');import montazh as M
from piper import PiperVoice,SynthesisConfig
from faster_whisper import WhisperModel
from concurrent.futures import ThreadPoolExecutor
WD='.matin/zhana-zhyl';P=json.load(open('Мәтін/zhana-zhyl.json'))['scenes']
rd=lambda f,sr:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
W=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2,num_workers=2);n=lambda s:re.sub(r'\W','',s.lower())
def hear(f):
    ws=[dict(w=w.word.strip(),s=w.start,e=w.end) for s in W.transcribe(rd(f,16000),language='kk',word_timestamps=True)[0] for w in s.words];return ws
pick={}
mp=rd('Раскадровка/дауыс_4_аязата.mp3',48000);o=0      # үлгіде естілген дәл сол жазбалар
for i,s in enumerate((0,1,3,5)):
    b=[]
    for k in range(3):
        f=f'.matin/dv/4_аязата_{i}_{k}p.wav';x=rd(f,48000);y=mp[o:o+len(x)];m=min(len(x),len(y));b.append((abs(np.fft.irfft(np.fft.rfft(y[:m],2*m)*np.conj(np.fft.rfft(x[:m],2*m)))).max()/np.sqrt((x[:m]**2).sum()*(y[:m]**2).sum()),k,f,len(x)))
    b=max(b);print('сахна',s,'үлгі',b[1],'ұқсастық %.3f'%b[0]);assert b[0]>.9;pick[s]=b[2];o+=b[3]+19000
v=PiperVoice.load(os.path.expanduser('~/.cache/matin-piper/kk_KZ-issai-high.onnx'))
for s in(2,4):
    t=P[s]['text'].replace('*','');fs=[]
    for k in range(4):
        f=f'.matin/dv/az_{s}_{k}'
        with wave.open(f+'.wav','wb') as w:v.synthesize_wav(t,w,syn_config=SynthesisConfig(speaker_id=0,length_scale=1.0,noise_scale=.8,noise_w_scale=.9))
        subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.wav','-af','rubberband=pitch=0.9:formant=preserved,highpass=f=80,treble=g=2.5:f=5000','-ar','48000','-ac','1',f+'p.wav'],check=True);fs.append(f+'p.wav')
    with ThreadPoolExecutor(2) as ex:h=list(ex.map(hear,fs))
    q=[difflib.SequenceMatcher(None,n(t),n(''.join(w['w'] for w in x))).ratio() for x in h];k=int(np.argmax(q));pick[s]=fs[k];print('сахна',s,'анықтығы',[round(a,2) for a in q])
# Whisper + үзілістер бойынша дәлденген сөз басталуы (осы жазбаларға ғана жарайды)
S={0:[0,.5],1:[0,.62,.78,1.05,1.72,2.02,2.24,2.36,2.70],2:[.2,.60,.96,1.56,1.76,2.0,2.38],3:[0,.58,1.32,2.02,2.52],4:[0,.78,1.24,1.96,2.36],5:[0,.3,.56,.88]}
tl=[]
for s in range(6):
    f=f'{WD}/scene{s:02d}.wav';x=rd(pick[s],48000);a=np.where(np.abs(x)>.012)[0];x=x[max(0,a[0]-2000):a[-1]+5000]
    x=x*(.12/np.sqrt((x[np.abs(x)>.02]**2).mean()))
    with wave.open(f,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
    open(WD+'/t.txt','w').write(P[s]['text']);h=hear(f);ws,q=M.align(M.read_text(WD+'/t.txt'),h);d=len(x)/48000
    r=np.sqrt((x[:len(x)//960*960].reshape(-1,960)**2).mean(1));sil=[];st=None
    for i,z in enumerate(list(r<.012)+[False]):
        if z and st is None:st=i
        elif not z and st is not None:
            if i-st>=5:sil.append((round(st*.02,2),round(i*.02,2)))
            st=None
    print(s,round(d,2),'q',round(q,2),' '.join(f"{w['w']}@{w['s']:.2f}" for w in ws),'| ЕСТІ',' '.join(f"{w['w']}@{w['s']:.2f}" for w in h),'| үнсіз',sil)
    for j,w in enumerate(ws):w['s']=S[s][j];w['e']=S[s][j+1]-.02 if j+1<len(ws) else round(d-.1,2)
    tl.append(dict(i=s,s=0,e=d,words=ws))
json.dump(dict(scenes=tl),open(WD+'/timeline.json','w'),ensure_ascii=False)
