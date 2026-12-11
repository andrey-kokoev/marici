"""Exact incidence tests for possible Euclidean PGA decoders of 8 -> 17.
The impossibility arguments use perpendicular bisectors, not numerical fitting.
"""
from collections import Counter
from itertools import combinations
from check_separate_arm_growth import grow, initial_pair, two_arm_step, shared_square
from check_square_source_growth import complementing_turn


def audit():
    p,_=two_arm_step(initial_pair()); marks=0
    for a,r in enumerate(p):
        for b in r:
            marks+=1;g,C,U=shared_square(p,(a,b));h=grow(g,C,U,(4,4))
            other,_=complementing_turn(g,C,U);old=set(range(8));pent=set(range(5))
            # Compare over the identity of the eight, not by output labels.
            rows={frozenset(h[i]&old):i for i in range(8,17)};assert len(rows)==9
            iso=list(range(8))+[rows[frozenset(other[i]&old)] for i in range(8,17)]
            assert len(set(iso))==17 and all({iso[j] for j in other[i]}==h[iso[i]] for i in range(17))
            assert all(len(h[i]&h[j])==(3 if j in h[i] else 4) for i,j in combinations(range(17),2))
            assert Counter(len(h[i]&pent) for i in range(8,17))=={2:2,3:5,4:2}
            # One step on the abstract ring reverses EVERY sign; two preserve it.
            ring=[v for i in range(4) for v in (C[i],U[i],8+2*i,9+2*i)]
            shift=dict(zip(ring,ring[1:]+ring[:1]));shift[16]=16
            assert all((shift[j] in other[shift[i]])!=(j in other[i]) for i,j in combinations(range(17),2))
    print(marks,'marks: same extension over the eight; pair counts 3/4; pentagon contact sizes 2:2, 3:5, 4:2; turn reverses all 136 signs.')

if __name__=='__main__':audit()
