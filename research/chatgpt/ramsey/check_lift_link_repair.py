"""Exact extension capacity after a single inherited edge flip (old pentagon fixed)."""
from itertools import combinations
from check_alternate_lift_capacity import edge, X, bit


def capacity(flip):
    return extension_capacity(lambda i,j: edge(i,j) ^ (tuple(sorted((i,j))) == flip))


def extension_capacity(col, visit=None):
    def mono(t):
        return len({col(i,j) for i,j in combinations(t,2)}) == 1
    if any(mono(t) for t in combinations(X,4)):
        return 'illegal'
    triangles = [(sum(1<<i for i in t), col(*t[:2])) for t in combinations(X,3) if mono(t)]
    rows = [a for a in range(1<<len(X)) if not any(a & m == (m if k else 0) for m,k in triangles)]
    pairs = [[(1<<i)|(1<<j) for i,j in combinations(X,2) if col(i,j)==k] for k in (0,1)]
    def links(a,b):
        return tuple(k for k,s in enumerate((~(a|b),a&b)) if not any(s&m==m for m in pairs[k]))
    # An identical row cannot recur unless it permits a self-link.
    colors = {(a,b):links(a,b) for a in rows for b in rows if a<=b}
    best = ()
    def grow(q, candidates, es):
        nonlocal best
        if visit is not None:
            visit(q, es)
        if len(q)>len(best): best=q
        for pos,b in enumerate(candidates):
            def attach(i, cs):
                if i==len(q):
                    grow(q+(b,), [c for c in candidates[pos:] if colors[b,c]], es+(cs,)); return
                for k in colors[q[i],b]:
                    if any(cs[j]==es[i][j]==k and ((q[j]&q[i]&b) if k else (~(q[j]|q[i]|b)&((1<<len(X))-1))) for j in range(i)): continue
                    if any(cs[j]==cs[h]==es[i][j]==es[i][h]==es[h][j]==k for j,h in combinations(range(i),2)): continue
                    attach(i+1,cs+(k,))
            attach(0,())
    grow((),rows,())
    return len(best)


if __name__=='__main__':
    def orbit(p):
        def move(i,s,r): return i if i==10 else i//5*5+(s*(i%5)+r)%5
        return {tuple(sorted(move(i,s,r) for i in p)) for s in (1,-1) for r in range(5)}
    pending = {p for p in combinations(X,2) if p[1]>=5}
    while pending:
        p=min(pending); group=orbit(p); pending-=group
        print(p,len(group),capacity(p),flush=True)
