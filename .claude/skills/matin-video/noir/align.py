import json,sys,re
plan,wj,out=sys.argv[1:4]; P=json.load(open(plan)); W=json.load(open(wj))
norm=lambda s:re.sub(r"[^\w]","",s.lower())
H=[]
for w,a,b in W:
    n=norm(w)
    for i,c in enumerate(n): H.append((c,a+(b-a)*i/len(n),a+(b-a)*(i+1)/len(n)))
words=[];C=[]
for ci,ch in enumerate(P["text"].split("|")):
    for w in ch.split():
        for c in norm(w): C.append((c,len(words)))
        words.append(dict(w=w,c=ci))
sim=[set(x) for x in ("аәыіе","оөұүу","кқгғх","нң","иійы","сшщз","бпв","дт")]
def sc(a,b): return 2 if a==b else (1 if any(a in s and b in s for s in sim) else -1)
n,m=len(C),len(H); D=[[0]*(m+1) for _ in range(n+1)]
for i in range(n+1): D[i][0]=-i
for j in range(m+1): D[0][j]=-j
for i in range(1,n+1):
    for j in range(1,m+1): D[i][j]=max(D[i-1][j-1]+sc(C[i-1][0],H[j-1][0]),D[i-1][j]-1,D[i][j-1]-1)
i,j=n,m
while i and j:
    if D[i][j]==D[i-1][j-1]+sc(C[i-1][0],H[j-1][0]):
        w=words[C[i-1][1]]; w["s"]=H[j-1][1]; w.setdefault("e",H[j-1][2]); i-=1;j-=1
    elif D[i][j]==D[i-1][j]-1:i-=1
    else:j-=1
for k,w in enumerate(words):
    if "s" not in w: w["s"]=w["e"]=words[k-1]["e"]
    if k and w["s"]<words[k-1]["s"]: w["s"]=words[k-1]["s"]+.05
    w["s"]=round(w["s"],2);w["e"]=round(max(w["e"],w["s"]+.1),2)
json.dump(words,open(out,"w"),ensure_ascii=False)
c=-1
for w in words:
    if w["c"]!=c: print();c=w["c"]
    print(w["w"],w["s"],end="  ")
