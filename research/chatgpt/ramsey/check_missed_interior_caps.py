"""Sharpness of the two first-side bounds. No solver or catalogue needed."""
from itertools import combinations
from check_entry_star_audit import base
from check_boundary_orientation import legal, matrix


CASES = [
    ((7, 12), 2, [
        (0,5,7,8,9,10,12,13), (1,3,5,6,7,9,11,12,13),
        (0,1,2,3,4,5,7,10,12,14), (0,1,2,6,7,8,9,10,16),
        (0,1,4,6,7,10,11,12,14), (0,2,3,8,9,10,11,12,19),
        (0,2,3,4,7,8,11,15,18,19), (0,2,5,6,11,12,15,17,20)]),
    ((7,), 3, [
        (0,5,7,8,9,10,13), (1,3,5,7,9,11,13),
        (4,6,7,8,11,12,13,15,16), (1,2,4,5,9,12),
        (0,1,5,6,10,11,15,17,18), (0,1,4,6,7,9,10,12,16),
        (0,1,2,3,6,7,8,11,12,15,18), (2,3,6,8,10,11,18,19,20)])]


def check():
    h,p=base();y=14
    for omitted,cap,rows in CASES:
        m=matrix(h)
        for i in omitted:m[i,y]=False
        for j,r in enumerate(rows,15):m.update({(i,j):i in r for i in range(j)})
        legal(m,23)
        hits=[j for j in range(15,23) if m[p,j]]
        assert len(hits)==cap and all(m[i,j] for i in omitted for j in hits)
        assert all(not m[i,j] for i in (2,y) for j in hits)
        assert sorted(sum(m[i,j] for i in (0,1)) for j in hits)==([0] if cap==3 else [])+[1,1]
        for a,b in combinations(hits,2):
            assert m[a,b]==any(not (m[0,j] or m[1,j]) for j in (a,b))
        for j in set(range(15,23))-set(hits):
            assert m[2,j] or m[y,j] or (m[0,j] and m[1,j])
        print(f'Misses {omitted}: {cap} new first neighbors at p, legal at 23.')

if __name__=='__main__':check()
