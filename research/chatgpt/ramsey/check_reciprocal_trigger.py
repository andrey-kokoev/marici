"""Freeze the reciprocal-row test, then test its timing on the actual batch
and on its proper subsets. No host, target row or comparison used to select."""
from itertools import combinations
from check_cross_route_return import initial_pair,two_arm_step,run
from check_pivot_preparation import pentagon_bags,blue_pair_templates,marks

def candidates(g):
    V=set(range(len(g)));quads=[set(q) for q in combinations(sorted(V),4) if all(j not in g[i] for i,j in combinations(q,2))];out=set()
    for a,(_,d) in blue_pair_templates(g).items():
        must=set(a)|d
        for s in combinations(sorted(V-must),6-len(must)):
            row=must|set(s);parts=pentagon_bags(g,row)
            if set(a) in parts and sorted(map(len,parts))==[1,1,1,1,2] and all(row&q for q in quads):out.add(tuple(sorted(row)))
    return sorted(out)

def append(g,r):
    n=len(g);return [s|({n} if v in r else set()) for v,s in enumerate(g)]+[set(r)]
if __name__=='__main__':
    p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));
    def induced(L):return [{j for j,v in enumerate(L) if v!=u and m[tuple(sorted((u,v)))]} for u in L]
    for L in [list(range(k)) for k in (5,8,13)]+[list(range(14))+list(t) for n in range(4) for t in combinations((14,15,16),n)]:
        g=induced(L);print('base',len(L),'batch members',L[14:],'proposals',[[L[j] for j in r] for r in candidates(g)])
    g=induced(list(range(16)))
    while len(g)<24:
        c=candidates(g);print('forward',len(g),'rows',c,'preparation marks',[(m.kind,m.source) for m in marks(g)])
        if len(c)!=1:break
        g=append(g,c[0])
