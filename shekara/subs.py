"""Дұрыс мәтінді (p<N>.txt, *маңызды* сөз жұлдызшамен, жол = субтитр блогы) Whisper уақытына байлау -> p<N>.subs.json"""
import sys,json,re,difflib,os
n,wf=sys.argv[1:3]; D=os.path.dirname(os.path.abspath(__file__)); MARK=sys.argv[3] if len(sys.argv)>3 else ""
norm=lambda s:re.sub(r'[^\wа-яәғқңөұүһі]','',s.lower())
hc,ht=[],[]
for w,a,b in json.load(open(wf)):
    k=norm(w)
    for i,ch in enumerate(k): hc.append(ch); ht.append((a+(b-a)*i/len(k),a+(b-a)*(i+1)/len(k)))
lines=[l.split() for l in open(f'{D}/p{n}.txt',encoding='utf8') if l.strip()]
fix={i:float(l[0][1:]) for i,l in enumerate(lines) if l[0][0]=='@'}  # '@44.6 мәтін' = блок басын қолмен бекіту
lines=[l[1:] if i in fix else l for i,l in enumerate(lines)]
uc,own=[],[]; W=[]
for li,l in enumerate(lines):
    for w in l:
        for ch in norm(w): uc.append(ch); own.append(len(W))
        W.append(dict(x=w.replace('*',''),k='*' in w,l=li))
t=[None]*len(uc)
for m in difflib.SequenceMatcher(None,uc,hc,autojunk=False).get_matching_blocks():
    for i in range(m.size): t[m.a+i]=ht[m.b+i]
print('сәйкестік %d%%'%(100*sum(x is not None for x in t)/len(t)))
kn=[i for i,x in enumerate(t) if x]
for i in range(len(t)):
    if t[i] is None:
        l=max([k for k in kn if k<i],default=None); r=min([k for k in kn if k>i],default=None)
        if l is None: t[i]=(t[r][0],)*2
        elif r is None: t[i]=(t[l][1],)*2
        else: v=t[l][1]+(t[r][0]-t[l][1])*(i-l)/(r-l); t[i]=(v,v)
for wi,w in enumerate(W):
    ix=[i for i,o in enumerate(own) if o==wi]
    w['a']=round(t[ix[0]][0],2) if ix else W[wi-1]['a']; w['e']=round(t[ix[-1]][1],2) if ix else w['a']
S=[]
for li in range(len(lines)):
    g=[w for w in W if w['l']==li]
    if li in fix:
        d=fix[li]-g[0]['a']; q=max(.05,g[-1]['e']-fix[li])/max(.05,g[-1]['e']-g[0]['a'])
        for w in g: w['a']=round(fix[li]+(w['a']-g[0]['a']-0)*q,2) if w is not g[0] else w['a']
        g[0]['a']=fix[li]
    S.append(dict(a=g[0]['a']-.05,b=g[-1]['e']+.35,w=[dict(x=w['x'],k=w['k'],a=w['a']) for w in g]))
for a,b in zip(S,S[1:]): a['b']=min(a['b'],b['a'])
json.dump(dict(mark=MARK,subs=S),open(f'{D}/p{n}.subs.json','w'),ensure_ascii=False)
for s in S: print('%.2f-%.2f'%(s['a'],s['b']),' '.join(w['x'] for w in s['w']))
