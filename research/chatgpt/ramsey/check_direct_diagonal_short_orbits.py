"""Complement the four-role classification: allow unoriented step orbits of length 1..3."""
from itertools import combinations, permutations
from math import gcd, prod


def short_orbits():
    for h in range(1, 4):
        for e in (-1, 1):
            # X^h=e; reduce 1+X+X^2+X^3 before taking the norm.
            c = [sum(e**(k//h) for k in range(4) if k%h == i) for i in range(h)]
            for j in range(h):
                for t in (-1, 1):
                    if (j,t) == (0,1): continue  # final vertex equals second
                    f = [v-t*(i==j) for i,v in enumerate(c)]
                    det = sum((-1)**sum(a>b for a,b in combinations(p,2))*prod(
                        f[(a-b)%h]*(e if a<b else 1) for b,a in enumerate(p))
                              for p in permutations(range(h)))
                    assert det
                    for m in range(5,abs(det)+1):
                        if det%m: continue
                        for r in range(1,m):
                            if gcd(r,m)!=1 or (r**h-e)%m: continue
                            steps = [pow(r,k,m) for k in range(4)]
                            if (sum(steps)-t*steps[j])%m: continue
                            d = {s*x%m for x in steps for s in (1,-1)}
                            q = [sum(steps[:k])%m for k in range(5)]
                            if len(d)==2*h and len(set(q))==5 and all(
                                ((q[b]-q[a])%m in d)==(b-a in (1,4))
                                for a,b in combinations(range(5),2)):
                                yield m,r,h


if __name__ == '__main__':
    rows = sorted(set(short_orbits()))
    print(rows)
    assert rows == [(5,1,1)]
