"""Verify two old-clique proofs for a single outer site on every directed mark."""
from itertools import combinations
from check_cover_mark_locality import graph,state,up,updated,third_y_row
from check_pivot_pair_exclusion import blocked_split

TAIL=[(0,1,18),(0,6,10),(0,6,11),(0,11,12),(1,6,12,19),(1,6,17,19),(1,9,13,19),(9,10,17),(10,11,13,19)]
HEAD=[(0,1,18),(0,2,14,19),(1,2,18),(1,11,14),(2,11,17,19),(9,10,17),(9,11,13,19),(10,11,13,19)]

def run(mark):
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};s=up(up(state(seed,mark,None)));g=graph(s)
    for i,row in enumerate(updated(s,third_y_row),17):
        for v in row:g[v].add(i)
        g[i]=set(row)
    c,=(v for v in range(8,17) if {5,6,7}<=g[v]);assert blocked_split(g,set(g)-{18}-g[18])
    for e,qs in enumerate((TAIL,HEAD)):
        # Match only the old edges used in the certificate, not a reference child.
        pairs={pair:len(q)==3 for q in qs for pair in combinations(q,2)};d={0:mark[0],1:mark[1],13:c,18:18,19:19};used=set().union(*map(set,qs))
        def match():
            if any((d[j] in g[d[i]])!=y for (i,j),y in pairs.items() if i in d and j in d):return False
            if used<=d.keys():return True
            v=max(used-d.keys(),key=lambda i:sum(i in t and bool(d.keys()&set(t)) for t in pairs))
            for w in sorted(set(g)-set(d.values())):
                d[v]=w
                if match():return True
            del d[v];return False
        assert match();assert all(all((d[j] in g[d[i]])==(len(q)==3) for i,j in combinations(q,2)) for q in qs)
        def blocked(z):
            while True:
                n=len(z)
                for q in qs:
                    y=len(q)==3
                    if any(z[v]!=y for v in q if v in z):continue
                    free=set(q)-z.keys()
                    if not free:return True
                    if len(free)==1:z[free.pop()]=not y
                if n==len(z):return False
        z={13:False,19:False,18:True,e:True}
        assert blocked(z.copy()) if e==1 else all(blocked({**z,11:y}) for y in (False,True))
    print(mark,'both old-clique proofs passed')

if __name__=='__main__':
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):run((i,j))
