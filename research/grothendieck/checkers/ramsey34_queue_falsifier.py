"""Look for a fixed parent assignment where the first queued output fails but another succeeds."""
from itertools import combinations
from ramsey34_directed_readout_growth import T,key

def extensions(h,old,oldkeys):
    keys={key(x,h[-1]) for x in h[:-1]};fresh=sorted(keys-oldkeys)
    obs=[(n,{key(*e) for e in combinations((*p,h[-1]),2)}) for n in (3,4) for p in combinations(h[:-1],n-1)]
    return [m for bits in range(1<<len(fresh)) for m in [old|frozenset(k for i,k in enumerate(fresh) if bits>>i&1)] if all((not s<=m) if n==3 else bool(s&m) for n,s in obs)]

h=[1,-1];q=[];k=key(*h);states=[frozenset(),frozenset([k])];counts=[]
while states:
    for x in h:
        for y in h[1:2]+h[:1]+h[2:]:
            z=T(x,y)
            if z not in h and z not in q:q.append(z)
    if not q:break
    keys={key(*e) for e in combinations(h,2)};first=q[0];nextstates=[];hits=[]
    for m in states:
        a=extensions(h+[first],m,keys);nextstates+=a
        if not a:
            for other in q[1:]:
                w=extensions(h+[other],m,keys)
                if w:hits.append((m,other,w[0]-m));break
    counts.append((len(h),list(q),len(states),len(hits)))
    if hits:
        m,other,extra=hits[0];print('first example',h,'queue',q,'old 1-keys',sorted(m),'extra 1-keys',sorted(extra),'alternative',other);break
    h.append(q.pop(0));states=nextstates
print(counts)
