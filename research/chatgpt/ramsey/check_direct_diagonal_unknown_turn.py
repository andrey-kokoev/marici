"""Classify unit multipliers under four distinct unoriented step roles. No modulus cutoff."""
from itertools import permutations, combinations
from math import gcd, prod


def norm(e, c):
    # Multiplication by c(X) in Z[X]/(X^4-e), columns indexed by 1,X,X²,X³.
    return sum((-1)**sum(i > j for i,j in combinations(p,2)) *
               prod(c[(row-col)%4]*(e if row < col else 1)
                    for col,row in enumerate(p)) for p in permutations(range(4)))


def candidates():
    for e in (-1,1):
        for j in range(4):
            for t in (-1,1):
                n = abs(norm(e, [1-t*(i==j) for i in range(4)]))
                assert n  # adjugate implies m divides n for any common root mod m
                for m in range(9,n+1):  # eight nonzero steps
                    if n%m: continue
                    for r in range(1,m):
                        steps = [pow(r,k,m) for k in range(4)]
                        if gcd(m,r)!=1 or (r**4-e)%m or (sum(steps)-t*steps[j])%m: continue
                        d = {s*a%m for s in (-1,1) for a in steps}
                        q = [sum(steps[:k])%m for k in range(5)]
                        if len(d)!=8 or len(set(q))!=5: continue
                        first = lambda a,b: (b-a)%m in d
                        if not all(first(q[i],q[k])==(k-i in (1,4)) for i,k in combinations(range(5),2)): continue
                        bad = next((v for v in combinations(range(m),4) if len({first(a,b) for a,b in combinations(v,2)})==1), None)
                        yield m,r,bad


if __name__ == '__main__':
    rows = sorted(set(candidates()))
    print(rows)
    assert rows == [(17,2,None),(17,9,None),(41,3,(0,2,4,6)),(41,14,(0,2,4,6))]
