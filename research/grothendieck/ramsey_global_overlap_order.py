"""Sharp examples for the order sufficient to determine a bad family's
inclusion-exclusion weight. Same-color demands, all of size r >= 3. The two
families have equal labeled intersection sizes through order h-1 and unequal
numbers of distinct forced pairs. Coordinates encode membership, not pair
verdicts. This is about term weights, not determination of type multiplicity."""
from itertools import combinations
from math import comb

def trial(r):
 h=1+(r-1).bit_length();examples=[]
 for parity in (0,1):
    cells=[x for x in range(1<<h) if x.bit_count()%2==parity]+[(1<<h)-1]
    for i in range(h):cells.extend([1<<i]*(r-(1<<(h-2))-1))
    blocks=[frozenset(p for p,x in enumerate(cells) if x>>i&1) for i in range(h)];assert len(set(blocks))==h and all(len(s)==r for s in blocks)
    overlaps=[len(frozenset.intersection(*t)) for d in range(1,h+1) for t in combinations(blocks,d)]
    fixed=len(set().union(*(set(combinations(sorted(s),2)) for s in blocks)));examples.append((overlaps,fixed,len(cells)))
 a,b=examples;assert a[0][:-1]==b[0][:-1] and set((a[0][-1],b[0][-1]))=={1,2} and abs(a[1]-b[1])==1 and a[2]==b[2]
 print('size',r,'order',h,'sites',a[2],'fixed pair counts',a[1],b[1])
if __name__=='__main__':
 for r in (3,4,5,6,7,8,9,16):trial(r)
