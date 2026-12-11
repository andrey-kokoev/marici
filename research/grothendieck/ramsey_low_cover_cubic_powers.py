"""Expand marked three-cover counts into a fixed exponential-polynomial basis.

Run to print coefficients c[h,j] of binom(s,j)*h**(s-j), where s=n-3 and
both counts have an outside factor binom(n,3). No coefficient is fitted.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod

from ramsey_low_cover_cubic import three_cover_counts


@lru_cache(None)
def tail_product(r1,r2):
    """(exp(z)-E3(z))**r1 * (exp(2*z)-E3(2*z))**r2 in the z**j exp(h*z) basis."""
    if not (r1 or r2):
        return {(0,0):1}
    lam=1 if r1 else 2
    previous=tail_product(r1-1,r2) if r1 else tail_product(0,r2-1)
    out=Counter()
    for (h,j),c in previous.items():
        out[h+lam,j]+=c
        for v in range(4):
            out[h,j+v]-=c*Fraction(lam**v,factorial(v))
    return {key:c for key,c in out.items() if c}


def group_signatures():
    """Return counts grouped by shift j, numbers of tail types, and empty-type weight."""
    # q<=8, and at most seven nonempty types contribute c! for 0<=c<=3.
    scale=840*6**7
    counts,weights=Counter(),Counter()
    for h,multiplicity in ((0,1),(1,3),(3,3)):
        edges=[pair for i,pair in enumerate((3,5,6)) if h>>i&1]
        # Representatives: no edge, one edge, two incident edges.
        types=[x for x in range(1,8) if all(x&e!=e for e in edges)]
        demands=[(tuple(i for i,a in enumerate(types) if a&x), x.bit_count()) for x in types]
        misses=[tuple(i for i,a in enumerate(types) if not (a&x)) for x in (0,*types)]
        hit_offset=[sum(1<<i for i in indices) for indices in misses]
        for sig in product(range(5),repeat=len(types)):
            q=1  # The empty subset of the marked cover always gives equality.
            for indices,k in demands:
                r=sum(sig[i] for i in indices)
                if r<k:
                    break
                q+=r==k
            else:
                free=sum(1<<i for i,c in enumerate(sig) if c==4)
                r=free.bit_count()
                fixed=tuple(c if c<4 else 0 for c in sig)
                j=sum(fixed)
                denom=q*prod(factorial(c) for c in fixed)
                assert scale%denom==0
                w=multiplicity*(scale//denom)
                counts[1,j,r,0]+=w
                for indices,mask in zip(misses,hit_offset):
                    r2=(free&mask).bit_count()
                    j2=sum(fixed[i] for i in indices)
                    # The empty neighbor type does not affect any demand. It
                    # has weight 1 for counts and 2 for independent attachments.
                    weights[2,j,r-r2,r2]+=w<<j2
    return counts,weights,scale


def expand(groups,scale):
    out=Counter()
    for (base,offset,r1,r2),weight in groups.items():
        for (h,j),coefficient in tail_product(r1,r2).items():
            out[base+h,offset+j]+=weight*coefficient
    return {key:Fraction(value*factorial(key[1]),scale) for key,value in out.items() if value}


def evaluate(terms,n):
    if n<3:
        return 0
    s=n-3
    value=comb(n,3)*sum(c*comb(s,j)*h**(s-j) for (h,j),c in terms.items() if j<=s)
    assert value.denominator==1
    return int(value)


def main():
    counts,weights,scale=group_signatures()
    formulas=[expand(groups,scale) for groups in (counts,weights)]
    for n in range(3,16):
        assert tuple(evaluate(f,n) for f in formulas)==three_cover_counts(n)
    for name,formula in zip(('N3','W3'),formulas):
        print(f'{name}: {len(formula)} terms')
        for h in sorted({h for h,j in formula}):
            print(h, ' '.join(f'{j}:{formula[h,j]}' for j in sorted(j for base,j in formula if base==h)))
    print('Direct marked-sum check passed for n=3..15.')


if __name__=='__main__':
    main()
