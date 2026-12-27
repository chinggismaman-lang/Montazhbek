# сценарий мәтіні + естілген сөздердің уақыты -> words<N>.js ;  python3 align.py N heard.json
import sys,json,re,difflib
n,h=sys.argv[1:];T=dict(l.rstrip("\n").split("|",1) for l in open("texts.txt"))[n]
W=[w for w in T.split() if re.search(r"\w",w)];H=json.load(open(h));N=lambda s:re.sub(r"\W","",s.lower())
hc=[];hs=[];he=[]
for w,s,e in H:
    q=N(w)
    for k,c in enumerate(q):hc.append(c);hs.append(s+(e-s)*k/len(q));he.append(s+(e-s)*(k+1)/len(q))
uc=[];uw=[]
for i,w in enumerate(W):
    for c in N(w):uc.append(c);uw.append(i)
S=[None]*len(uc);E=S[:]
for a,b,m in difflib.SequenceMatcher(None,uc,hc,autojunk=False).get_matching_blocks():
    for k in range(m):S[a+k]=hs[b+k];E[a+k]=he[b+k]
K=[i for i,x in enumerate(S) if x is not None];print(n,"сәйкестік",round(len(K)/len(uc),3))
for i in range(len(S)):
    if S[i] is None:
        p=max([k for k in K if k<i],default=None);q=min([k for k in K if k>i],default=None)
        if p is None:S[i]=E[i]=S[q]
        elif q is None:S[i]=E[i]=E[p]
        else:S[i]=E[p]+(S[q]-E[p])*(i-p-1)/(q-p);E[i]=E[p]+(S[q]-E[p])*(i-p)/(q-p)
o=[]
for i,w in enumerate(W):
    ix=[k for k in range(len(uc)) if uw[k]==i];o.append([w,round(S[ix[0]],2),round(max(E[ix[-1]],S[ix[0]]+.08),2)])
for i in range(1,len(o)):o[i][1]=max(o[i][1],o[i-1][1]+.05);o[i][2]=max(o[i][2],o[i][1]+.08)
open(f"words{n}.js","w").write("window.WORDS="+json.dumps(o,ensure_ascii=False))
print(" ".join(f"{w}@{s}" for w,s,e in o) if len(sys.argv)>2 and n in("2",) else "")
