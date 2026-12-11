"""Old-clique implications on three reserved slots. No trial rows or endpoint."""
from itertools import combinations
from check_frontier_pivot_saturation import prefix,frontier_row


def state():
    g=prefix(17);r,_=frontier_row(g,set(range(5)),set(range(8)),(4,4),(4,5));g.append(r)
    for i in r:g[i].add(19)
    return g


def local_roles(g):
    pivots={17,18,19};holes={3};V=set(range(17));mono=lambda q,c:all((j in g[i])==c for i,j in combinations(q,2))
    # A vertex missed by a hole (a vertex missed by all three slots) cannot be missed by all slots.
    nonempty={v for v in V if any(h!=v and h not in g[v] for h in holes)}
    capped={}
    for v in V:
        for p in pivots & g[v]:
            for t in combinations(sorted(g[p]&g[v]),3):
                if mono(t,False):capped[v]=(p,t);break
    singles=nonempty&capped.keys();assert singles=={14,15}
    assert mono((14,15,17),True);return capped,singles


def clauses(g):
    # A literal is (slot, old vertex, required first-class flag).
    for red,k in [(True,4),(False,5)]:
        for m in range(1,2 if red else 4):
            for q in combinations(range(len(g)),k-m):
                if all((j in g[i])==red for i,j in combinations(q,2)):
                    for S in combinations('ABC',m):yield [(s,i,not red) for s in S for i in q]


def close(cs,fixed):
    vals=fixed.copy();why={}
    for _ in range(61):
        before=len(vals)
        for c in cs:
            if any(vals.get((s,i))==v for s,i,v in c):continue
            left=[lit for lit in c if lit[:2] not in vals]
            if not left:return None,c,why
            if len(left)==1:
                s,i,v=left[0];vals[s,i]=v;why[s,i]=c
        if len(vals)==before:return vals,None,why
    raise AssertionError('no fixed point')


if __name__=='__main__':
    g=state();print('caps and singleton vertices',local_roles(g));cs=list(clauses(g));fixed={(s,i):True for s in 'ABC' for i in (17,18,19)}
    fixed.update({(s,i):s==a for s in 'ABC' for i,a in [(15,'A'),(14,'B')]})
    for i,value in [(10,True),(4,False),(12,False)]:
        assumed={**fixed,('C',i):not value};v,c,why=close(cs,assumed);assert v is None
        fixed['C',i]=value;print('C',i,value,'contradiction:',c)
