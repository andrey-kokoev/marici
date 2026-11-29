"""Multiplicity for a tensor with specified demand indices. Reconstruct each
anchor's at most r site signatures using intersections through order
2+floor(log2 r). Independent parity control at the smaller weight-only order."""
from collections import Counter
from itertools import combinations
from math import factorial,prod

def masks(xs,k):return (sum(1<<x for x in z) for z in combinations(xs,k))
def tensor(blocks,K):
 return {sum(1<<i for i in J):len(set.intersection(*(blocks[i] for i in J))) for k in range(1,K+1) for J in combinations(range(len(blocks)),k)}

def recover(n,d,T):
 r=max(T[1<<i] for i in range(d));K=1+r.bit_length();atoms=Counter()
 for a in range(d):
    aa=1<<a;loc=[aa]*T[aa];prev=[]
    for j in range(d):
        if j==a:continue
        jj=1<<j;test=[(s,T[s|aa|jj]) for k in range(K-1) for s in masks(prev,k)]
        for sub in combinations(range(len(loc)),T[aa|jj]):
            if all(sum(loc[i]&s==s for i in sub)==v for s,v in test):break
        else:raise ValueError('inconsistent anchor')
        for i in sub:loc[i]|=jj
        prev.append(j)
    atoms.update(x for x in loc if x&-x==aa)
 unused=n-sum(atoms.values());assert unused>=0;atoms[0]=unused
 assert all(sum(m for x,m in atoms.items() if x&s==s)==v for s,v in T.items())
 return atoms,factorial(n)//prod(factorial(m) for m in atoms.values())

if __name__=='__main__':
 for parity in (0,1):
    cells=[b for b in range(16) if b.bit_count()%2==parity]+[0];blocks=[{j for j,b in enumerate(cells) if b>>i&1} for i in range(4)];T=tensor(blocks,4);a,N=recover(9,4,T);assert +a==Counter(cells);print('four-sets',parity,N)
 # Independent count: fix the first four-set by symmetry and count ordered
 # triples of other four-sets with every double intersection 2 and triple 1.
 B=list(masks(range(9),4));f=B[0];others=[s for s in B if (s&f).bit_count()==2];H=Counter()
 for x in others:
    for y in others:
        if (x&y).bit_count()!=2 or (x&y&f).bit_count()!=1:continue
        for z in others:
            if all((z&w).bit_count()==2 for w in (x,y)) and all((z&u&v).bit_count()==1 for u,v in combinations((f,x,y),2)):H[(f&x&y&z).bit_count()]+=len(B)
 print('direct',H);assert H=={1:181440,0:362880}
 # Non-power-of-two test with repeated site signatures, including mixed sizes.
 blocks=[{0,1,2},{1,2,3,4,5,6,7},{0,1,2,4,6,7,8},{0,3,8},{0,2,4,5,6,7,8},{1,3,8}];T=tensor(blocks,4);a,N=recover(10,6,T);assert +a==Counter(sum(1<<i for i,b in enumerate(blocks) if v in b) for v in range(10));print('(3,7) six indexed demands',N)
