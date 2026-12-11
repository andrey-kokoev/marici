"""Same new-witness predicate on a pre-existing first-sign two-edge path.
No named filler, forbidden extra cycle, or prescribed new contact row."""
from check_shared_turn_chain import candidates,cuts,pent_turn
from check_marked_cycle_difference import difference
from itertools import combinations
from collections import Counter


def closes(old,new,paths):
    outside=set(new)-set(old)
    return all(v in old[u] and w in old[v] and new[u]&new[w]&outside for u,v,w in paths)


def paths_from_eight(g,m,o):
    D=difference(g,m,o);C={v for e,vv in D.items() if vv for v in e};assert len(C)==4
    for (a,b),v in D.items():
        assert abs(v)==1
        u,d=(a,b) if v==1 else (b,a);spoke,=g[d]-C;yield u,d,spoke


def check(old,new,m,o,k):
    paths=[pent_turn(old,m)] if o is None else list(paths_from_eight(old,m,o))
    return closes(old,new,paths)


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};stats=Counter()
    for a in seed:
        for h in seed[a]:
            m=a,h;g=seed;seen={}
            def visit(G,tag):
                rec=(tag,m,frozenset((i,j,j in row) for i,row in G.items() for j in G if i!=j));assert seen.setdefault(len(G),rec)==rec
            def predecessors(G,o,k,n):
                for _,old,t in cuts(G,m,o,k,n):
                    if (t is None)!=(n==5):continue
                    try:ok=check(old,G,m,t,k)
                    except (ValueError,AssertionError,KeyError):continue
                    if ok:yield old
            visit(g,None)
            for _ in range(2):
                for k,n,o in [(4,8,None),(5,13,5)]:
                    allg=list(candidates(g,k,n));sq=[H for H in allg if check(g,H,m,o,k)]
                    hits=[H for H in sq if list(predecessors(H,5,k,len(g)))==[g]]
                    stats[k,len(allg),len(sq),len(hits)]+=1
                    g,=hits;visit(g,5)
                for k,n in [(5,8),(4,5)]:
                    g,=predecessors(g,5,k,n);visit(g,None if n==5 else 5)
    print('target k, candidates, close paths, unique critical inverse:',stats)

if __name__=='__main__':audit()
