"""Experimental preparation batch on the old prefix after the boundary batch.
Both proposals are induced first paths on the marked eight. No chart,
preparation recognizer, desired order, or row-to-row link selects a row.
"""
from itertools import combinations
from check_companion_side_growth import constraints,reduce_units,implications
from ramsey_batch_links import wire_footprints


def path_preparation(g,p,frame,seed,edge,growing_first):
    C,U=frame.corners,frame.spokes;A=C|U;tail,head=edge
    mid,=g[tail]&C&seed;ends=(C&seed)-{mid}
    # The seed path lies in the pentagon. The other uses the middle
    # corner's spoke and its matched spoke, both outside the seed.
    spoke,=g[mid]&U;mate,=g[spoke]&U
    end,=(v for v in ends if (head in g[v])==growing_first)
    paths={'exterior':{end,mid,spoke,mate},'seed':(C&seed)|{head}}
    n=len(g);old={e:e[1] in g[e[0]] for e in combinations(range(n),2)}
    cs=constraints(range(n+1),old);E=[(i,n) for i in range(n)]
    rows={};blocked={};defaults={}
    for key,R in paths.items():
        assert sorted(len(g[i]&R) for i in R)==[1,1,2,2]
        mask={(i,n):i in R for i in A}
        units,proof=reduce_units(cs,mask)
        if units is None:
            blocked[key]=proof;continue
        fixed=implications(cs,E,units)
        if fixed is None:raise ValueError('unexpected signed conflict')
        defaults[key]={i for i,j in E if (i,j) not in fixed}
        rows[key]={i for i in range(n) if fixed.get((i,n),i in g[p])}
    out,trace=wire_footprints(g,list(rows.values()),(4,5))
    return out,rows,blocked,defaults,trace
