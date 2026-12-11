"""Transpose the named-root finish sum. IE over failures, not core graphs."""
from itertools import combinations, combinations_with_replacement
from collections import Counter
from math import factorial,prod


def term(types,d,a):
    m=len(types); pairs=list(combinations(range(m),2))
    edge={(i,j):1<<k for k,(i,j) in enumerate(pairs) if not types[i]&types[j]}
    def mask(X):return sum(edge.get(p,0) for p in combinations(X,2))
    failures=set()
    for T in combinations(range(m),3):
        E=mask(T)
        if E.bit_count()==3:failures.add((E,0))
    for k in range(min(m,a+1)+1):
        for X in combinations(range(m),k):
            hit=0
            for i in X:hit |= types[i]
            if k+max(1,d-hit.bit_count())>a:failures.add((0,mask(X)))
    # Merge intersections with identical forced red and forced absent pairs.
    coeff=Counter({(0,0):1})
    for r,b in failures:
        if not r|b:return 0
        for (u,v),w in list(coeff.items()):
            if w and not ((u&b)|(v&r)):coeff[u|r,v|b]-=w
    return sum(w*(1<<(len(edge)-(u|v).bit_count())) for (u,v),w in coeff.items() if w)


def total(m,d,a):
    return sum(factorial(m)//prod(factorial(c) for c in Counter(t).values())*term(t,d,a)
               for t in combinations_with_replacement(range(1<<d),m))


def direct(m,d,a):
    n=1+m+d; rest=list(combinations(range(1,n),2)); subs=list(combinations(range(n),a+1)); triples=list(combinations(range(n),3)); good=0
    for bits in range(1<<len(rest)):
        red={(0,i) for i in range(1,d+1)}|{p for j,p in enumerate(rest) if bits>>j&1}
        if any(all(p in red for p in combinations(T,2)) for T in triples):continue
        if any(not any(p in red for p in combinations(X,2)) for X in subs):continue
        good+=1
    return good

if __name__=='__main__':
    checks=0
    for m in range(5):
        for d in range(4):
            if m+d>5:continue
            for a in range(1,m+d+2):
                assert total(m,d,a)==direct(m,d,a);checks+=1
    print('verified fixed-start counts:',checks)
    print('m=3,d=2,a=3:',total(3,2,3))
