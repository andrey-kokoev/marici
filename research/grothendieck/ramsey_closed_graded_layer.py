"""Finite inclusion-exclusion formula for an exact graded path, with signed edge marks.
Bit index of {i,j}, i<j, is j*(j-1)//2+i so restriction is a bit mask.
No graph search in formula()/cut(). exhaustive() is a separate small-order check.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb


def edges(vertices):
    return sum(1<<(j*(j-1)//2+i) for i,j in combinations(sorted(vertices),2))


def unions(marks,events):
    # Group inclusion-exclusion terms with equal forced edge sets. A zero-edge
    # event is certain (e.g. a forbidden singleton); cancellation handles it.
    c={marks:1}
    for event in sorted(set(events)):
        d=Counter(c)
        for u,w in c.items(): d[u|event]-=w
        c={u:w for u,w in d.items() if w}
    return c


def cut(n,N,caps,mark,parent):
    """Weak grade bounds at named prefix lengths. parent(p,m) is a marked
    count of triangle-free parents, with arbitrary fixed population weights."""
    if any(b<0 for _,b in caps):return 0
    P,F=mark
    if P&F:return 0
    old=(1<<comb(n,2))-1; delta=comb(N,2)-comb(n,2)
    neg=unions(F,(edges(x) for j,b in caps for x in combinations(range(j),b+1)))
    pos=unions(P,(edges(x) for x in combinations(range(N),3) if x[-1]>=n))
    total=0
    for u,c in neg.items():
        for v,d in pos.items():
            if u&v:continue
            total+=c*d*(1<<(delta-((u|v)&~old).bit_count()))*parent(v&old,u&old)
    return total


def formula(n,N,grades,mark,parent):
    """grades = {prefix length: exact grade}; no intermediate population needed."""
    gs=sorted(grades.items());assert all(n<=j<=N for j,_ in gs)
    return sum((-1)**sum(e)*cut(n,N,[(j,a-b) for (j,a),b in zip(gs,e)],mark,parent)
               for e in product((0,1),repeat=len(gs)))


def scalar(N,a):return formula(0,N,{N:a},(0,0),lambda p,m:1)


def exhaustive(N):
    triangles=[edges(s) for s in combinations(range(N),3)]
    subsets=sorted(((len(s),edges(s)) for k in range(N+1) for s in combinations(range(N),k)),reverse=True)
    return {g:next(k for k,s in subsets if not g&s) for g in range(1<<comb(N,2)) if not any(g&t==t for t in triangles)}


def check():
    layers={n:exhaustive(n) for n in range(6)}
    for n in range(1,6):
        pred=[scalar(n,a) for a in range(1,n+1)]
        assert pred==[sum(b==a for b in layers[n].values()) for a in range(1,n+1)]
        print(n,pred)
    # Nonuniform source and named mark prevent accidental use of exchangeability.
    weights={g:1+g for g in layers[3] if layers[3][g]==2}
    @lru_cache(None)
    def parent(p,m):return sum(w for g,w in weights.items() if g&p==p and not g&m)
    checked=0
    for a,b in ((2,2),(2,3),(3,3),(3,4)):
        @lru_cache(None)
        def middle(p,m):return formula(3,4,{4:a},(p,m),parent)
        for mark in ((0,0),(edges([0,4]),edges([1,3])),(edges([0,1]),edges([2,3,4]))):
            direct=sum(weights.get(g&7,0) for g,grade in layers[5].items() if grade==b and layers[4][g&63]==a and g&mark[0]==mark[0] and not g&mark[1])
            whole=formula(3,5,{4:a,5:b},mark,parent)
            assert whole==direct==formula(4,5,{5:b},mark,middle);checked+=1
        middle.cache_clear()
    print('weighted, marked two-step contractions checked:',checked)

if __name__=='__main__':check()
