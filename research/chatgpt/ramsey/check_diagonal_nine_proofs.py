"""Explain column 9 by short covers of pair collisions. In each outer row,
classify common seats by the sign at 9; every same-sign pair (repeats allowed)
must miss a second triple. First test for a common compulsory missed triple.
Then group by small old tags; search for a compact second-triple cover."""
from itertools import combinations as K
from collections import Counter
from check_diagonal_third_common import parent,rows,add

def find():
    g=parent((4,4));X=rows(g,[13,18],[19]);V=set(range(21));data={};
    for r in X:
        h=add(g,r);C=rows(h,[18,19],[])
        for b in (False,True):
            L=[V-z for z in C if (9 in z)==b];ts=[t for t in K(range(21),3) if all(j not in h[i] for i,j in K(t,2))];always=set.intersection(*L);shared=[t for t in ts if set(t)<=always];
            data[tuple(sorted(r)),b]=L,ts;print('9',b,'common misses',sorted(always),'common triples',shared[:3])
    # For each sign find one two-way split of ALL candidate rows, across
    # all outer rows. For each pair of classes, seek a universal missed triple.
    for b in (False,True):
        cases=[(L,set(ts)) for (r,on),(L,ts) in data.items() if on==b];ans=None
        for k in range(5):
            for tags in K(range(21),k):
                groups={};
                for L,ts in cases:
                    cells={}
                    for miss in L:
                        key=tuple(i in miss for i in tags);cells[key]=cells.get(key,V)&miss
                    for x in cells:
                        for y in cells:
                            if y<x:continue
                            left=cells[x]&cells[y];opts={t for t in K(sorted(left),3) if t in ts};key=(x,y);groups[key]=opts if key not in groups else groups[key]&opts
                    if not all(groups.values()):break
                else:
                    ans=tags,{k:min(opts) for k,opts in groups.items()};break
            if ans is not None:break
        print('sign',b,'tag proof',ans,flush=True)
if __name__=='__main__':find()
