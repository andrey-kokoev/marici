"""Compare the two 3,5 bands against the two diagonal cuts. Audit only."""
from itertools import combinations
from collections import Counter
from check_local_square_double_return_36 import forward,root,one


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    residues={i*i%17 for i in range(1,17)}
    for a in seed:
        for h in seed[a]:
            m=a,h; g,t=forward(seed,m,None); H,_=forward(g,m,t)
            b,w,_=root(g,m,t); s=(b,w,a,one((g[b]&g[a])-{w})); exit=[one(g[i]-set(s)) for i in s]
            bands=[[{c,exit[(j+d)%4],exit[(j+2)%4]} for j,c in enumerate(s)] for d in (1,-1)]
            assert set(map(frozenset,bands[0]))=={frozenset(H[i]&g.keys()) for i in H.keys()-g.keys() if H[i]&g.keys()}
            order=[a,h]+sorted(g.keys()-{a,h}); maps=[(0,1)]
            for j,v in enumerate(order[2:],2):
                maps=[p+(x,) for p in maps for x in range(17) if x not in p and all(((x-y)%17 in residues)==(u in g[v]) for u,y in zip(order[:j],p))]
            outcomes=[]
            for p in maps:
                blocks=[{u for u,y in zip(order,p) if (x-y)%17 in residues} for x in set(range(17))-set(p)]
                row=[]
                for arms in bands:
                    assert all(sum(r<=B for B in blocks)==2 for r in arms)
                    counts=Counter(sum(r<=B for r in arms) for B in blocks)
                    row.append(tuple(sorted(counts.items())))
                outcomes.append(row)
            separate=((0,1),(1,8)); fused=((0,5),(2,4))
            assert sorted(outcomes)==sorted([[separate,fused],[fused,separate]])
    print('Ten marks: requiring separate witnesses pairs each square orientation with exactly one diagonal design.')

if __name__=='__main__':audit()
