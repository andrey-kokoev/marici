"""Closed degree-and-cover coefficients, with no catalogue of finished graphs.

Fix a marked k-cover and classify its outside vertices by neighbor type.
For each assignment of type counts, weight by the number of vertices of
degree d and divide by the number of minimum covers. Then divide the
pooled root incidences by L * binom(L-1,d) for one fixed start.

Run without arguments to check the records used by the HTML cover table.
"""
from collections import Counter
from csv import DictReader
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb, factorial, lcm, prod
from pathlib import Path

from ramsey_cover_union_mobius import mark_orbits


@lru_cache(None)
def marks(k):
    return tuple((types,weight) for types,u,weight in mark_orbits(k) if not u)


def coefficients(L,k):
    """Return C_k(L,d) for each d, with 0 <= d < L."""
    assert 1<=L<=10 and 0<=k<=min(6,L)
    if k==0:
        return (1,)+(0,)*(L-1)
    s=L-k
    scale=lcm(*range(1,(1<<k)+1))
    reciprocal=[0]+[scale//q for q in range(1,(1<<k)+1)]
    factorials=tuple(factorial(i) for i in range(s+1))
    sums=[0]*L
    for types,multiplicity in marks(k):
        if any(t.bit_count()>s for t in types):
            continue
        all_sets=sum(1<<t for t in types)
        demand=[sum(1<<t for t in types if t.bit_count()>>b&1) for b in range(3)]
        hits={a:sum(1<<t for t in types if a&t) for a in types}
        tset=set(types)
        internal=[sum(((1<<i)|(1<<j)) not in tset for j in range(k) if i!=j)
                  for i in range(k)]
        d0,d1,d2=demand
        for outside in combinations_with_replacement(types,s):
            # A bit at position t stores the hit count r(t) bit by bit.
            b0=b1=b2=b3=0
            for x in outside:
                h=hits[x]
                carry0=b0&h
                carry1=b1&carry0
                b3^=b2&carry1
                b2^=carry1
                b1^=carry0
                b0^=h
            eq2=~(b2^d2)
            eq1=~(b1^d1)
            unequal_hi=(~b2&d2)|(eq2&~b1&d1)|(eq2&eq1&~b0&d0)
            if unequal_hi&~b3:
                continue
            tight=all_sets&~b3&eq2&eq1&~(b0^d0)
            q=tight.bit_count()  # Includes the empty marked set.
            assignments=factorials[s]//prod(factorials[c] for c in Counter(outside).values())
            weight=multiplicity*reciprocal[q]*assignments
            for x in outside:
                sums[x.bit_count()]+=weight
            for i,deg in enumerate(internal):
                t=1<<i
                outside_degree=(b0>>t&1)+2*(b1>>t&1)+4*(b2>>t&1)+8*(b3>>t&1)
                sums[deg+outside_degree]+=weight
    result=[]
    for d,count in enumerate(sums):
        value,remainder=divmod(comb(L,k)*count,scale*L*comb(L-1,d))
        assert remainder==0
        result.append(value)
    return tuple(result)


def main():
    path=Path(__file__).with_name('ramsey_small_cover_table.csv')
    with path.open(newline='') as f:
        ref={(int(r['labels']),int(r['degree'])):tuple(map(int,r['cover_coefficients'].split(';')))
             for r in DictReader(f)}
    for L in range(3,11):
        for k in range(min(L-1,6)+1):
            expected=tuple(ref[L,d][k] if len(ref[L,d])>k else 0 for d in range(L))
            assert coefficients(L,k)==expected,(L,k)
        print(f'L={L}: all {L} degrees checked',flush=True)


if __name__=='__main__':
    main()
