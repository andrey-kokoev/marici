"""Exact cap expansion of the four-center nested face modes with three free cuts."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import product
from math import prod

unit=[tuple(int(i==j) for i in range(4)) for j in range(4)]
bins=[{unit[0]:1}]+[{unit[j]:1,unit[j-1]:-1} for j in range(1,4)]+[{unit[3]:-1}]

@lru_cache(None)
def weight(seq):
    if not seq:return {(0,0,0,0):1}
    q=Counter()
    for i,v in weight(seq[:-1]).items():
        for j,w in bins[seq[-1]].items():q[tuple(a+b for a,b in zip(i,j))]+=v*w
    return {i:v for i,v in q.items() if v}


def events(ct,s):
    active=[i for i,v in enumerate(ct) if v<=s]
    if len(active)<=s:return [(1,())]
    opts=[(s,active[i],s-i) for i in range(s+1)]
    return [((-1)**(m.bit_count()+1),tuple(e for j,e in enumerate(opts) if m>>j&1)) for m in range(1,1<<len(opts))]


@lru_cache(None)
def modes(nfree=3):
    groups=defaultdict(Counter)
    for ct in product(range(5),repeat=4):
        for es in product(*(events(ct,s) for s in range(4))):
            ev=sum((e for _,e in es),());l=tuple(max((s+1 for s,k,h in ev if k<=i),default=0) for i in range(4))
            if nfree is not None and len(set(l)-{0})!=nfree:continue
            # A tighter cap on a later cut and a larger tail implies this cap.
            ev=tuple(e for e in ev if not any(f!=e and f[0]>=e[0] and f[1]<=e[1] and f[2]<=e[2] for f in ev))
            groups[l,ev][tuple(sorted(ct))]+=prod(v for v,_ in es)
    out=defaultdict(Counter)
    for (l,ev),cs in groups.items():
        base=Counter()
        for seq,v in cs.items():
            if v:base.update({k:v*w for k,w in weight(seq).items()})
        base={i:v for i,v in base.items() if v}
        if not base:continue
        def visit(i,seq,ns):
            if i==4:
                z=out[l,ns]
                for j,v in weight(tuple(sorted(t for g in seq for t in g))).items():
                    for k,w in base.items():z[tuple(a+b for a,b in zip(j,k))]+=v*w
                return
            for n in range(4):
                for g in product(range(l[i]),repeat=n):
                    a=seq+(g,)
                    if all(sum(t<=s for tg in a[k:] for t in tg)<=h for s,k,h in ev):visit(i+1,a,ns+(n,))
        visit(0,(),())
    return {k:{i:v for i,v in q.items() if v} for k,q in out.items() if any(q.values())}

def check():
    # l after anchoring has three distinct positive values, so m is the omitted cut.
    diag={};summary={};zero=(0,0,0,0)
    for (l,e),q in sorted(modes().items()):
        m=next(i for i in range(4) if i+1 not in l);a={tuple(h-1 for h in k):v*(-1)**sum(e) for k,v in q.items() if k[m]}
        i=next((j+1 for j in range(3) if l[j]==l[j+1]),0);der=int(m<i)
        assert e==(unit[i] if der else zero)
        if not der:assert a=={zero:-1}
        if der and m==i-1:diag[i]=a
        summary[i,m]=e
    assert len(summary)==16
    assert diag[1]=={(1,0,0,0):2,(2,-1,0,0):-1}
    assert diag[2]=={(0,1,0,0):2,(0,2,-1,0):-1,(1,0,0,0):-2,(1,1,-1,0):1}
    assert diag[3]=={(0,0,1,0):2,(0,0,2,-1):-1,(0,1,0,0):-2,(0,1,1,-1):1}
    print('all sixteen three-cut operators and diagonal multipliers verified')

if __name__=='__main__':check()
