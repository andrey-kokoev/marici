"""Compare literal future red-contact requests with permitted singleton signatures."""
from collections import Counter
from itertools import combinations
from urllib.request import urlopen
from ramsey34_member_profile import profile


def catalogue(n):
    if n<=2:
        yield set()
        if n==2:yield {(0,1)}
        return
    with urlopen(f'https://users.cecs.anu.edu.au/~bdm/data/r34_{n}.g6',timeout=10) as f:
        for b in f:
            assert b[0]-63==n
            bits=((x-63)>>k&1 for x in b.strip()[1:] for k in range(5,-1,-1))
            yield {(i,j) for j in range(n) for i in range(j) if next(bits)}


def check(n,E):
    _,rows=profile(n,E); universe=range(1<<n); legal=[sum(1<<i for i in s) for s in rows]
    possible=[any(p&s==p for s in legal) for p in universe]
    classes={};live=Counter()
    for p in universe:
        sig=(possible[p],sum(1<<i for i in range(n) if possible[p|1<<i]))
        truth=tuple(possible[p|q] for q in universe)
        assert classes.setdefault(sig,truth)==truth
        if p.bit_count() in (1,2) and possible[p]:live[sig]+=1
    assert len(set(classes.values()))==len(classes)
    return sum(live.values()),len(live)

if __name__=='__main__':
    total=Counter()
    for n in range(1,9):
        for E in catalogue(n):
            a,b=check(n,E);total.update(parents=1,live_addresses=a,live_classes=b,parents_with_live_merge=int(a>b))
    print(total)
