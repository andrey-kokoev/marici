"""One frontier traversal: pass open wedges; expand a closed wedge across its square.
The rule has no target, size, or stage argument. This test still enumerates legal fills."""
from collections import Counter
from check_shared_turn_chain import candidates,cuts,pent_turn
from check_marked_cycle_difference import cycles
from check_common_square_obligation import closes


def frontier(g,m,tag):
    paths=[p for p in cycles(g,m) if tag is None or (tag not in p and not g[tag].intersection(p))]
    p,=paths;S=set(p);root=pent_turn({v:g[v]&S for v in S},m)
    pending=[root];seen=set();required=set()
    while pending:
        u,v,w=pending.pop()
        if (u,v,w) in seen:continue
        seen.add((u,v,w));other=(g[u]&g[w])-{v}
        if not other:
            required.add((u,v,w));continue
        x,=other;sq=(u,v,w,x)
        for c,d in zip(sq,sq[1:]+sq[:1]):
            pending.extend((c,d,t) for t in g[d]-set(sq))
    if not required:raise ValueError('empty frontier')
    return required


def inverse(G,m,o,k,n):
    for _,old,tag in cuts(G,m,o,k,n):
        if (tag is None)!=(n==5):continue
        try:F=frontier(old,m,tag)
        except (ValueError,KeyError):continue
        if not closes(old,G,F):continue
        # A local cut is not a history. Require a unique admissible route
        # back to the marked seed, using the same test at the previous level.
        if tag is not None and len(list(inverse(old,m,tag,k-1,5)))!=1:continue
        yield old,tag


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};stats=Counter()
    for a in seed:
        for h in seed[a]:
            m=a,h;g=seed;tag=None;seen={}
            def visit():
                state=m,tag,{(i,j,j in ns) for i,ns in g.items() for j in g if i!=j};assert seen.setdefault(len(g),state)==state
            visit()
            for _ in range(2):
                for k,n in ((4,8),(5,13)):
                    F=frontier(g,m,tag);pool=list(candidates(g,k,n));o=len(g) if tag is None else tag
                    accepted=[G for G in pool if closes(g,G,F) and list(inverse(G,m,o,k,len(g)))==[(g,tag)]]
                    stats[k,len(F),len(pool),len(accepted)]+=1
                    g,=accepted;tag=o;visit()
                for k,n in ((5,8),(4,5)):
                    (g,tag),=inverse(g,m,tag,k,n);visit()
    print('k, open paths, legal fills, accepted:',stats,'; double round trips exact')

if __name__=='__main__':audit()
