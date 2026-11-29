"""Integer table for the stated uniform-subset incidence relaxation, not a model."""
from itertools import combinations
from math import comb

def A(i,j):return (i-j)%13 in {1,5,8,12}
def uniform(n,r,b):return sum(all(A(i,j)==b for i,j in combinations(t,2)) for t in combinations(range(n),r))
rows=[(12,4,13),(6,5,12)] # multiplicity, true side, false side
for m,d,n in rows:assert d+n==17 and d<6 and uniform(n,3,True)==uniform(n,5,False)==0
for b in (True,False):
 counts=[]
 for r in range(2,19):
    rooted=sum(m*((d if r==2 else 0) if b else uniform(n,r-1,False)) for m,d,n in rows);assert rooted%r==0;counts.append(rooted//r)
 print(b,counts[:5]);assert counts[:5]==([39,0,0,0,0] if b else [114,296,324,126,0])
assert 39+114==comb(18,2)
print('actual required number of uniform triples from mixed-pair count:',comb(18,3)-sum(m*d*n for m,d,n in rows)//2)
