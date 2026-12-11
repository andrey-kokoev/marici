"""Finite checks for the all-n tree construction. No cover rows."""
from collections import Counter


def check(n):
    size=2+2*n
    edges=[(0,1)]+[(i//n,2+i) for i in range(2*n)]
    pins=[1,1]+[4<<i for i in range(2*n)]
    hits=Counter()
    for s in range(1<<size):
        if any((s>>u)&(s>>v)&1 for u,v in edges):continue
        hits[sum(w for i,w in enumerate(pins) if s>>i&1)]+=1
    p=sum(pins);b=sum(hits.values())
    a=sum(m<<(p-h) for h,m in hits.items())
    assert (b,a.bit_length()-1,b-a.bit_count())==(4**n+2**(n+1),p+1,2)
    # Maximum matching between adjacent values on a path: match as many
    # copies of the least remaining value as possible before moving right.
    rem=hits.copy()
    for h in sorted(hits):
        take=min(rem[h],rem[h+1]);rem[h]-=take;rem[h+1]-=take
    left=sum(rem.values());assert left==(2**n-1)**2+1
    print(f'n={n}: {left} of {b} hits remain')


if __name__=='__main__':
    for n in range(1,6):check(n)
