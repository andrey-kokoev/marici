"""Compare exact terminal relations across parent-symmetry classes. Both slots remain named.
The relation is computed by subtracting the union of forbidden rectangles, not from a finish table.
"""
from collections import Counter,defaultdict
from functools import reduce,lru_cache
from itertools import permutations,combinations
from ramsey_mixed_live_grade import parents,compile_state,trim,direct


def audit(g,order):
    I,raw=compile_state(g,(2,1,0,0));N=len(I);A=(1<<N)-1;n=len(g)
    def move(x,p):return sum(1<<p[i] for i in range(len(p)) if x>>i&1)
    acts=[tuple(I.index(move(s,p)) for s in I) for p in permutations(range(n)) if all((g[i]>>j&1)==(g[p[i]]>>p[j]&1) for i,j in combinations(range(n),2))]
    @lru_cache(None)
    def mask(x,k):return move(x,acts[k])
    def perm(st,k):
        d,b=st;return tuple(mask(x,k) for x in d),tuple(sorted(tuple(mask(x,k) for x in rect) for rect in b))
    start=trim((A,)*4,[tuple(b if j>>i&1 else A for i in order) for j,b in raw],True);level={():start}
    for _ in range(2):
        level={p+(I[z],):t for p,(d,boxes) in level.items() for z in range(N) if d[0]>>z&1 and (t:=trim(d[1:],[b[1:] for b in boxes if b[0]>>z&1],True)) is not None}
    ref=defaultdict(lambda:[0]*N)
    for w in direct(g,(2,1,0,0)):
        i,j,k,l=order;ref[w[i],w[j]][I.index(w[k])]|=1<<I.index(w[l])
    assert set(ref)<=set(level)
    def relation(st):
        (D,E),boxes=st
        return tuple(E&~reduce(int.__or__,(b for a,b in boxes if a>>z&1),0) if D>>z&1 else 0 for z in range(N))
    def canonrel(r):
        images=[]
        for k,p in enumerate(acts):
            rr=[0]*N
            for i,v in enumerate(r):rr[p[i]]=mask(v,k)
            images.append(tuple(rr))
        return min(images)
    by=defaultdict(dict);byorbit=defaultdict(set);states=set();sc=set()
    for prefix,st in level.items():
        r=relation(st);assert r==tuple(ref[prefix]);s=min(perm(st,k) for k in range(len(acts)));states.add(st);sc.add(s)
        by[r].setdefault(s,prefix);byorbit[canonrel(r)].add(s)
    print('states/languages',len(states),len(by),'orbits',len(sc),len(byorbit),'class sizes',sorted(Counter(map(len,byorbit.values())).items()),'empty orbit sources',len(byorbit.get((0,)*N,())))
    bycount=defaultdict(list)
    for r in byorbit:bycount[sum(v.bit_count() for v in r)].append(r)
    print('distinct finish counts',len(bycount),'first ambiguous count',next(((n,len(rs)) for n,rs in sorted(bycount.items()) if len(rs)>1),None))
    examples=[(sum(v.bit_count() for v in r),list(ps.values())[:2],[(I[i], [I[j] for j in range(N) if b>>j&1]) for i,b in enumerate(r) if b]) for r,ps in by.items() if any(r) and len(ps)>1]
    if examples:print('nonempty cross-class witness',min(examples,key=lambda x:x[0]))

if __name__=='__main__':
    for label,g in zip('AB',parents()):
        for o in [(0,1,2,3),(0,2,1,3)]:print(label,o);audit(g,o)
