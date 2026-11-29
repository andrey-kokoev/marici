"""Collapse all selected true-demand families with the same forced-pair union.
Mobius inversion and a subset sum on the pair lattice; no demand-family or
assignment-parent generation. Work O(m 2^m) after clique flags, m=binom(n,2).
"""
from itertools import combinations

def free_flags(n,r,P):
    size=1<<len(P);full=size-1;flags=bytearray([1])*size;index={p:i for i,p in enumerate(P)}
    for t in combinations(range(n),r):
        mask=sum(1<<index[e] for e in combinations(t,2));rem=full^mask;s=rem
        while True:
            flags[mask|s]=0
            if not s:break
            s=(s-1)&rem
    return flags

def solve(n,j,k):
    P=list(combinations(range(n),2));m=len(P);N=1<<m;red=free_flags(n,j,P);blue=free_flags(n,k,P);a=list(red);H=list(blue)
    for i in range(m):
        bit=1<<i
        for base in range(0,N,2*bit):
            for x in range(base,base+bit):
                y=x+bit;a[y]-=a[x];H[y]+=H[x]
    full=N-1;ans=sum(z*H[full^s] for s,z in enumerate(a) if z);direct=sum(red[s]*blue[full^s] for s in range(N));assert ans==direct
    return ans,sum(z!=0 for z in a)
if __name__=='__main__':
 for n in range(4,8):print(n,solve(n,3,4),flush=True)
