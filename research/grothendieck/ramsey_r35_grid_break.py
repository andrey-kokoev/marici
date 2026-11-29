"""Classify marked four-row failures by the exact step of the 8-site grid proof
that is lost on seven sites. Count a row multiset once, separately count each
possible marked missed site v; these need not have the same multiplicity."""
from collections import Counter
from itertools import combinations
from ramsey_r35_four_row_veto import audit,extensions,key

def run():
 d={0:()}
 for n in range(1,8):
    nxt={}
    for g in d.values():
        for b in extensions(g):nxt.setdefault(key(b),b)
    d=nxt
 marked=Counter();families=Counter();examples={}
 def record(g,r,miss):
    branches=[]
    for v in range(7):
        if not miss>>v&1:continue
        X=g[v];Y=127^(X|1<<v);deg=[(g[y]&Y).bit_count() for y in range(7) if Y>>y&1];pair=X.bit_count(),Y.bit_count();assert (pair,sorted(deg)) in [((2,4),[1,1,1,1]),((3,3),[0,1,1])];marked[pair]+=1;branches.append(pair)
        examples.setdefault(pair,(v,[p for p in combinations(range(7),2) if g[p[0]]>>p[1]&1],r))
    families[tuple(sorted(branches))]+=1
 for g in d.values():audit(g,record)
 print('marked',marked,'families',families,'examples',examples);assert sum(families.values())==67
if __name__=='__main__':run()
