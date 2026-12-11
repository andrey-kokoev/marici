"""Project out pair signs, then glue them back. Exact Boolean elimination; no external solver or stored defaults.
Constraints are derived from fours of actual sites. Keep the pivot unsigned.
"""
from itertools import combinations
from check_hinge_pivots import family


def reduce_cs(C):
    small=[]
    for c in sorted(C,key=lambda c:(len(c),tuple(sorted(c)))):
        if not any(d<=c for d in small):small.append(c)
    return set(small)


def glue(row,n,pivot):
    es=list(combinations(range(n),2));idx={e:i for i,e in enumerate(es,1)}
    need=set();quads=[tuple(idx[e] for e in combinations(f,2)) for f in combinations(range(n),4)]
    for q in quads:
        for c in (1,2):
            if any(row[i-1]==c for i in q):continue
            need.add(frozenset(i if c==1 else -i for i in q if not row[i-1] and i!=pivot+1))
    need=reduce_cs(need);stack=[];peak=len(need)
    while need:
        if frozenset() in need:return None
        by={}
        for q in need:
            for i in q:by.setdefault(i,[]).append(q)
        # A unit requirement fixes a pair outright. Otherwise eliminate the
        # pair with the fewest opposite-sign combinations; ties use site order.
        units=sorted(next(iter(q)) for q in need if len(q)==1)
        if units:
            u=units[0];stack.append((abs(u),[frozenset()] if u>0 else [],[frozenset()] if u<0 else []));need={q-{-u} for q in need if u not in q};continue
        v=min({abs(i) for i in by},key=lambda i:(len(by.get(i,()))*len(by.get(-i,())),i))
        pos=[q-{v} for q in by.get(v,[])];neg=[q-{-v} for q in by.get(-v,[])]
        stack.append((v,pos,neg));tail={q for q in need if v not in q and -v not in q}
        for a in pos:
            for b in neg:
                if not any(-i in b for i in a):tail.add(a|b)
        need=reduce_cs(tail);peak=max(peak,len(need))
    # A residual that is false demands its removed sign. Projection ensures
    # that no positive demand and negative demand can both be active.
    chosen={i+1 if v==1 else -i-1 for i,v in enumerate(row)} # negative for unconstrained pairs
    for v,p,m in reversed(stack):
        plus=any(not q&chosen for q in p);minus=any(not q&chosen for q in m)
        assert not (plus and minus)
        chosen.discard(v);chosen.discard(-v);chosen.add(v if plus else -v)
    assert all(not c or ((i in chosen)==(c==1)) for i,c in enumerate(row,1))
    assert all({int(i in chosen) for i in q if i!=pivot+1}=={0,1} for q in quads)
    first=tuple(1 if i in chosen else 2 for i in range(1,len(es)+1))
    second=first[:pivot]+(3-first[pivot],)+first[pivot+1:]
    return first,second,peak


def check():
    from check_slant_hinges_free_cut import observations, specialization, exceptions, X
    hs=(0,1,2);peaks=[]
    for row,n,idx in family(hs):
        pivot=idx[4,4,0];assert not row[pivot];first,second,peak=glue(row,n,pivot)
        assert [i for i,(x,y) in enumerate(zip(first,second)) if x!=y]==[pivot]
        peaks.append(peak)
    print(len(peaks),'legal cut classes; largest reduced constraint set:',max(peaks))
    v=specialization(next(f for f in exceptions(hs) if f.as_expr()==X**2-3))
    xs,t=observations(v,hs);edges=list(combinations(range(len(xs)),2))
    # No pivot: even one completion is impossible here.
    assert glue(tuple(t[e] for e in edges),len(xs),-1) is None
    print('Exceptional cut: contradiction without omitting any pair.')

if __name__=='__main__':check()
