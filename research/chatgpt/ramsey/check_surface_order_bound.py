"""Bounds on blank slots, not an enumeration of completed Ramsey rows."""
from itertools import combinations


def audit():
    # R(3,3)<=6: at a point with five incident links at least three
    # share a sign. Their three mutual links force a monochrome triangle.
    for first_degree in range(6):
        assert max(first_degree,5-first_degree)>=3
    # At order 9: first neighbours are second-independent of first edges
    # (at most 3); second neighbours avoid triangles of either sign (at most 5).
    degrees=[d for d in range(9) if d<=3 and 8-d<=5]
    assert degrees==[3] and (9*degrees[0])%2==1
    # For the lower certificate, deleting any rim site leaves a four-point
    # path. Its two independent classes cover all but one rim site.
    rim=range(5);adj=lambda i,j:(i-j)%5 in (1,4)
    for omitted in rim:
        path=[(omitted+k)%5 for k in range(1,5)]
        classes=path[::2],path[1::2]
        assert all(not adj(i,j) for c in classes for i,j in combinations(c,2))
        assert set(rim)-set().union(*classes)=={omitted}
    print('order 9 excluded by parity; two-slot capacity certified for all five rim omissions')

if __name__=='__main__':audit()
