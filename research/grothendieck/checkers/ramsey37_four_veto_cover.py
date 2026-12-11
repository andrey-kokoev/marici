"""Small blue-four certificates relative to the five-compatible families."""
from itertools import combinations
from urllib.request import urlopen


def certificate(code):
    n=ord(code[0])-63;bits=((ord(c)-63)>>k&1 for c in code[1:] for k in range(5,-1,-1));adj=[0]*n
    for j in range(n):
        for i in range(j):
            if next(bits):adj[i]|=1<<j;adj[j]|=1<<i
    ss=[0]
    for i,a in enumerate(adj):ss += [s|1<<i for s in ss if not s&a]
    S=[s for s in ss if all(s>>i&1 or s&a for i,a in enumerate(adj))]; F=[s for s in ss if s.bit_count()==5]
    M=[sum(1<<i for i,q in enumerate(F) if not s&q) for s in S]; assert all(M)
    packs=[]
    def visit(p,c):
        if len(p)==4:packs.append(p);return
        while c:
            j,*c=c;visit(p+[S[j]],[i for i in c if not M[i]&M[j]])
    visit([],list(range(len(S))))
    if not packs:return
    qs={}
    for q in ss:
        if q.bit_count()==4:
            v=sum(1<<i for i,p in enumerate(packs) if sum(not q&s for s in p)>=3)
            if v:qs[v]=q
    full=(1<<len(packs))-1;D={0:()}
    for v,q in qs.items():
        for u,w in list(D.items()):
            if len(w)+1<len(D.get(v|u,range(100))):D[v|u]=w+(q,)
    idx=lambda q:tuple(i for i in range(n) if q>>i&1)
    return len(packs),[(idx(q),sum(1 for p in packs if sum(not q&s for s in p)>=3)) for q in D.get(full,())]

if __name__=='__main__':
    with urlopen('https://users.cecs.anu.edu.au/~bdm/data/r36_17.g6',timeout=10) as f:
        for i,b in enumerate(f,1):
            if i<=2:print(i,certificate(b.strip().decode()))
