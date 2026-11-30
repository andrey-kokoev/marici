"""Complement to the 126 code: 18 specified blocks of 22. Pair by local rank.
Order-dependent: ranks do not identify individual attachment roles."""
from collections import defaultdict
from itertools import combinations,product
from ramsey_126_incidence_bijection import L,R,B,e,edges,legal


def sources():
    for k in (2,3,4):
        for es in combinations(sorted(edges(B)),k):
            E=set(es)
            for X,Y in product([set(t) for i in range(3) for t in combinations(B,i)],repeat=2):
                if len(X)==len(Y)==2:continue
                G=frozenset(E|{e(7,1),e(7,2)}|{e(1,i) for i in X}|{e(2,i) for i in Y})
                if not legal(G):continue
                for p in R:
                    u,v=sorted(set(R)-{p}); M={e(3,p),e(u,v)}
                    if (M<=E if k<4 else M==edges(B)-E):break
                else:raise AssertionError
                if k==3:
                    mid,=E-M;bit=int(p in mid);l=(1 if u in mid else 2) if X and Y else 3
                else:
                    small=next(t for t in (X,Y) if len(t)==1);bit=int(not small<={3,u});l=3
                yield (p,l,bit),G

def targets():
    for bit,(A,N) in enumerate(((L,R),(R,L))):
        for iso in N:
            pair=edges(set(N)-{iso});cross=[e(i,j) for i in A for j in N]
            for mask in range(512):
                G=frozenset({e(7,i) for i in A}|pair|{q for k,q in enumerate(cross) if mask>>k&1})
                if not legal(G):continue
                rows=[tuple(j for j in N if e(i,j) in G) for i in A];rots=[rows[k:]+rows[:k] for k in range(3)]
                assert len(set(map(tuple,rots)))==3
                anchor=A[rots.index(min(rots))];p,l=(iso,anchor) if bit==0 else (anchor,iso)
                yield (p,l,bit),G

def blocks(gen):
    h=defaultdict(list)
    for key,g in gen:h[key].append(g)
    assert len(h)==18 and all(len(v)==22 for v in h.values())
    return {k:sorted(v,key=lambda g:sorted(g)) for k,v in h.items()}
if __name__=='__main__':
    S,T=blocks(sources()),blocks(targets());assert S.keys()==T.keys()
    f={a:b for k in S for a,b in zip(S[k],T[k])};assert len(f)==len(set(f.values()))==396
    def fixed12(g):return all((e(1,i) in g)==(e(2,i) in g) for i in range(3,8))
    assert sum(map(fixed12,f))==0 and sum(map(fixed12,f.values()))==12
    print('396 rank matches; fixed under swapping labels 1 and 2: source 0, target 12.')
