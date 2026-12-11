"""Hit first triangles with six omissions; propagate old monochrome fours.
No SAT queries and no complete new row enumeration in the derivation."""
from itertools import combinations as K
from check_release_shadow_triangles import run

g=run((3,5),False);V=set(range(28));batch=set(range(24,28));F=set.intersection(*g[24:]);
def mono(q,b):return all((j in g[i])==b for i,j in K(q,2))
assert mono(sorted(batch),False)
T=[set(q) for q in K(sorted(F),3) if mono(q,True)];Q={b:[set(q) for q in K(sorted(V),4) if mono(q,b)] for b in (True,False)}
def masks(d,limit):
    if len(d)>limit:return set()
    t=next((q for q in T if not d&q),None)
    if t is None:return {frozenset(d|set(e)) for k in range(limit-len(d)+1) for e in K(sorted(F-d),k) if not any(q<=d|set(e) for q in Q[False])}
    return set.union(*(masks(d|{i},limit) for i in t))
D=masks({12},6);print('footprint masks',len(D));
def close(p,n):
    p=set(p);n=set(n);trace=[]
    while True:
        count=len(trace)
        for b,meet,miss in ((True,p,n),(False,n,p)):
            for q in Q[b]:
                if q&miss:continue
                u=q-meet
                if not u:return None,trace+[('conflict',b,sorted(q))]
                if len(u)==1:miss.update(u);trace.append((next(iter(u)),not b,sorted(q)))
        if len(trace)==count:return (p,n),trace
live=[]
for d in sorted(D,key=sorted):
    sol,trace=close(F-d,d);print('D',sorted(d),'unit',bool(sol),trace)
    if sol:
        p,n=sol
        assert not any(q<=p for q in Q[True]);extra=next(set(q) for k in range(len(V-p-n)+1) for q in K(sorted(V-p-n),k) if not any(t<=p|set(q) for t in Q[True]) and not any(t<=V-(p|set(q)) for t in Q[False]));print('witness extra first beyond forced',sorted(extra));live.append(d)
    else:
        assert {14,21,22}<=d and {2,3,5,6,10}<=F-d
        assert all(mono(sorted(t),False) for t in ({14,20,21,22},{11,16,18,24}))
        assert all(mono(sorted({2,3,20,b}),True) for b in (24,26,27))
        assert all(mono(sorted(t),True) for t in ({2,3,18,25},{5,6,16,25}))
        assert any(set(pair)<=F-d and mono(sorted({11,25,*pair}),True) for pair in [(7,23),(4,15)])
assert len(D)==6 and len(live)==3 and F-set.union(*map(set,live))=={0,1,2,3,6,10,21,23}
