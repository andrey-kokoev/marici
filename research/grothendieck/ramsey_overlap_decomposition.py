"""Two-set trial and a control for composition of three demands."""
from itertools import combinations
from collections import Counter
from math import comb
pairs=lambda s:set(combinations(sorted(s),2))
J={0,1,2};T=pairs(J);counts=Counter()
for K in combinations(range(9),4):
 F=pairs(K);v=len(J.intersection(K));assert len(T&F)==comb(v,2)
 ways=0 if T&F else 2**(36-len(T|F));assert ways==(2**27 if v<2 else 0);counts[v]+=1
assert all(counts[v]==comb(3,v)*comb(6,4-v) for v in range(4));print(sorted(counts.items()))
for blocks in [({0,1,2},{0,1,3},{0,1,4}),({0,1,2},{0,1,3},{0,2,3})]:
 assert all(len(a&b)==2 for a,b in combinations(blocks,2));print('three true triples:',len(set.union(*map(pairs,blocks))),'distinct fixed pairs')
