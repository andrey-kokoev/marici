"""Derive the degree bound for fixed-cover power formulas by cancellation.

In the forbidden/tight-set expansion, drop a family as soon as its selected
prefix U has |N(U)|>|U|. If the new set is T, the intersection of T with the
old U is deficient, comes later in decreasing-size order, and can be toggled.
The toggle reverses the sign and preserves the pinned neighbor counts.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, prod

from ramsey_low_cover_cubic import compositions, one_cover_weight, two_cover_count, two_cover_weight
from ramsey_low_cover_cubic_powers import expand, group_signatures


def marked_shapes(k):
    pairs=[(1<<i)|(1<<j) for i,j in combinations(range(k),2)]
    triples=[sum(1<<i for i in s) for s in combinations(range(k),3)]
    for h in range(1<<len(pairs)):
        edges=[e for i,e in enumerate(pairs) if h>>i&1]
        if any(sum((e&t)==e for e in edges)==3 for t in triples):
            continue
        yield [x for x in range(1<<k) if all(x&e!=e for e in edges)]


def surviving_terms(k,types,lambdas):
    """Return the normalized coefficients of binom(s,j)*h**(s-j)."""
    witnesses=sorted((x for x in types if x),key=lambda x:(-x.bit_count(),x))
    touch={u:tuple(x for x in types if u&x) for u in range(1<<k)}
    free={u:sum(lambdas[x] for x in types if not u&x) for u in range(1<<k)}
    counts=[0]*(1<<k)
    out=Counter()

    def walk(start,u,j,numer,denom,sign,tight):
        # j counts all pinned outside labels, with multiplicity.
        assert j<=u.bit_count()<=k
        out[free[u],j]+=Fraction(sign*factorial(j)*numer,denom*(tight+1))
        for i in range(start,len(witnesses)):
            t=witnesses[i]; union=u|t
            old_hits=sum(counts[x] for x in touch[t])
            new=tuple(x for x in touch[t] if not x&u)
            required=t.bit_count()
            limit=min(required-old_hits,union.bit_count()-j)
            for add in range(limit+1):
                if not new and add:
                    continue
                choices=compositions(add,len(new)) if new else [()]
                for c in choices:
                    for x,n in zip(new,c):
                        counts[x]=n
                    walk(i+1,union,j+add,
                         numer*prod(lambdas[x]**n for x,n in zip(new,c)),
                         denom*prod(factorial(n) for n in c),-sign,
                         tight+int(old_hits+add==required))
                    for x in new:
                        counts[x]=0

    walk(0,0,0,1,1,1,0)
    return {key:c for key,c in out.items() if c}


def formulas(k):
    unweighted,weighted=Counter(),Counter()
    for types in marked_shapes(k):
        unweighted.update(surviving_terms(k,types,{x:1 for x in types}))
        for a in types:
            weighted.update(surviving_terms(k,types,{x:1 if a&x else 2 for x in types}))
    return tuple({key:c for key,c in table.items() if c} for table in (unweighted,weighted))


if __name__=='__main__':
    n,w=formulas(3)
    counts,weights,scale=group_signatures()
    assert (n,w)==(expand(counts,scale),expand(weights,scale))
    print(f'k=3: same {len(n)} and {len(w)} terms, no j>3 terms generated')
    n,w=formulas(2)
    for labels in range(3,12):
        s=labels-2
        actual=[comb(labels,2)*sum(c*comb(s,j)*h**(s-j) for (h,j),c in f.items() if j<=s)
                for f in (n,w)]
        assert actual==[two_cover_count(labels),two_cover_weight(labels)]
    n,w=formulas(1)
    for labels in range(2,12):
        s=labels-1
        actual=labels*sum(c*comb(s,j)*h**(s-j) for (h,j),c in w.items() if j<=s)
        assert actual==one_cover_weight(labels)
    print('k=1 and k=2 also match the earlier formulas')
