"""Four-spare-unit distance templates with no step coprime to the label count."""
from math import gcd

from ramsey_affine13_short_records import fixed_graphs


def templates(n):
    assert n%2==0 and n>=4
    if n==12:
        return {(2,3)}
    if n>=16 and n%8==0:
        return {(2,n//2)}
    if n>=20 and n%8==4:
        s = n//4
        return {(2,2*s-2),(4,),(4,2*s),
                (2,s),(4,s),(2,s,2*s-2)}
    return set()


def multiplier_family(n,pattern):
    return {tuple(sorted(min((u*d)%n,(-u*d)%n) for d in pattern))
            for u in range(n) if gcd(u,n)==1}


if __name__=='__main__':
    for n in range(4,27,2):
        actual = set()
        for a,adj in fixed_graphs(n,[(1,1)]):
            if 2*a!=n-4:
                continue
            ds = tuple(d for d in range(1,n//2+1) if adj[0]>>d&1)
            if all(gcd(d,n)>1 for d in ds):
                actual.add(ds)
        reps = sorted(templates(n))
        families = [multiplier_family(n,d) for d in reps]
        assert actual==set().union(*families)
        assert len(actual)==sum(map(len,families))
        print(n,list(zip(reps,map(len,families))),len(actual))
