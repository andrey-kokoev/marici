"""Check the equality case at 23 and the broken inference at 24. No search."""
from check_missed_interior_caps import base, legal, matrix
from check_primary_cross_core import WITNESSES

A, B = {5, 8}, {9, 11}


def check():
    h, p = base()
    rows = [(0,4,7,8,9,10,11,12,13), (1,3,5,6,7,8,11,12,13),
            (1,2,4,6,7,11,12,14), (0,2,3,4,5,7,10,12,14),
            (0,1,3,7,9,10,14,17), (2,3,4,6,8,9,10,16,19),
            (0,1,4,5,10,11,15,18,20), (0,1,2,5,6,8,9,11,12,18)]
    for omitted, tail in [((7, 12), rows)]+[((i,), t) for i, t in WITNESSES.items()]:
        m = matrix(h)
        for i in omitted:m[i,14] = False
        for j,r in enumerate(tail,15):m.update({(i,j):i in r for i in range(j)})
        legal(m,15+len(tail))
        later = range(15,15+len(tail))
        misses = lambda D: {j for j in later if not any(m[i,j] for i in D)}
        a,b,s = misses(A),misses(B),misses({p})
        assert a<=s and len(a)<=2 and len(b)<=2 and len(b&s)<=1
        mixed = set(later)-a-b
        y_hits = set(later)-misses({14})
        if omitted==(7,12):
            assert len(set(later)-s)==2 and len(y_hits)==3
            assert y_hits==a|(b&s) and not y_hits&mixed
            j,k=sorted(a);assert m[j,k] and m[9,j]!=m[9,k] and m[11,j]!=m[11,k]
            print('23: simultaneous first-side and primary caps attained')
        else:
            assert mixed&y_hits
            print('24: omitted',omitted,'square-edge coverage and primary hit at',min(mixed&y_hits))

if __name__=='__main__':check()
