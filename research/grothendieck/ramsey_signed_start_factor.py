"""Check the signed Pascal recursion and the combined six-label example."""
from collections import Counter
from itertools import combinations


def row(L):
    c = Counter((len(S), L-1 in S)
                for d in range(L) for S in combinations(range(1,L),d))
    return [(c[d,True],c[d,False]) for d in range(L)]


def finishes(A):
    labels = range(6)
    edges = list(combinations(range(1,6),2))
    triples = [set(combinations(T,2)) for T in combinations(labels,3)]
    sized = {k:[set(combinations(T,2)) for T in combinations(labels,k)]
             for k in (3,4,5)}
    root = {(0,a) for a in A}
    c = Counter()
    for mask in range(1<<len(edges)):
        E = root|{e for i,e in enumerate(edges) if mask>>i&1}
        if any(T<=E for T in triples):
            continue
        a = next((k for k in (5,4,3) if any(not T&E for T in sized[k])),None)
        if a in (3,4):
            c[a] += 1
    return c


if __name__=='__main__':
    assert row(2)==[(0,1),(1,0)]
    for L in range(3,15):
        p = row(L-1)
        assert row(L)==[tuple(a+b for a,b in zip(x,y))
                        for x,y in zip([(0,0)]+p,p+[(0,0)])]
    assert row(6)[2]==(4,6)
    assert all(finishes(A)=={3:150,4:96} for A in combinations(range(1,6),2))
    print('Signed starts verified through L=14; the six-label cell is (4u+6)(150x^3+96x^4).')
