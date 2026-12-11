"""Power formulas for fixed minimum cover size via union Möbius inversion.

The 4411 cancellation permits the pinned neighbor counts at a union U to
sum to at most |U|. This calculator takes the sum over families with union U
by Möbius inversion on U, instead of enumerating every family of constraints.
"""
import argparse
from collections import Counter
from csv import writer
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from functools import lru_cache
from math import comb, factorial, lcm, prod
import sys

from ramsey_cover_overlap_action import formulas as family_formulas
from ramsey_low_cover_cubic import cubic_pieces


def mark_orbits(k):
    for graph in shapes(k):
        aut=[order for order,image in degree_orderings(graph) if image==graph]
        labels=factorial(k)//len(aut)
        types=independent_masks(graph)
        unseen=set(range(1<<k))
        while unseen:
            u=min(unseen)
            orbit={sum(((u>>v)&1)<<i for i,v in enumerate(order)) for order in aut}
            unseen.difference_update(orbit)
            yield types,u,labels*len(orbit)


def degree_orderings(graph):
    degrees=[row.bit_count() for row in graph]
    groups=[[i for i,d in enumerate(degrees) if d==value] for value in sorted(set(degrees))]
    for blocks in product(*(permutations(group) for group in groups)):
        order=sum(blocks,())
        yield order,tuple(sum(((graph[v]>>w)&1)<<j for j,w in enumerate(order)) for v in order)


def independent_masks(graph):
    return tuple(x for x in range(1<<len(graph)) if all(not (x>>v&1 and x&row)
                                                         for v,row in enumerate(graph)))


@lru_cache(None)
def shapes(k):
    # Deleting the last vertex leaves a smaller triangle-free graph. Conversely,
    # every independent neighborhood extends it. Canonicalize within degree blocks.
    if not k:
        return ((),)
    result=set()
    for parent in shapes(k-1):
        for x in independent_masks(parent):
            child=tuple(row|((x>>v&1)<<(k-1)) for v,row in enumerate(parent))+(x,)
            result.add(min(image for _,image in degree_orderings(child)))
    return tuple(sorted(result))


def scaled_reciprocals(k):
    scale=lcm(*range(1,(1<<k)+1))
    return scale,[0]+[scale//q for q in range(1,(1<<k)+1)]


def pinned_profiles(types,u,reciprocal,max_pinned=None):
    """Yield the pinned labels, scaled coefficient, and bit-sliced hit counts."""
    dim=u.bit_count()
    limit=dim if max_pinned is None else min(dim,max_pinned)
    assert 0<=limit<=7  # The implementation uses three bits per hit count.
    pinned=tuple(x for x in types if x&u)
    d0,d1,d2=(sum(1<<x for x in types if x.bit_count()>>i&1) for i in range(3))
    hits={x:sum(1<<t for t in types if t&x) for x in pinned}
    tests=[]
    v=u
    while True:
        within=sum(1<<x for x in types if x and x&v==x)
        tests.append((within,1 if (dim-v.bit_count())%2==0 else -1))
        if not v:
            break
        v=(v-1)&u
    for j in range(limit+1):
        for chosen in combinations_with_replacement(pinned,j):
            b0=b1=b2=0
            for x in chosen:
                hit=hits[x]
                carry=b0&hit
                b0^=hit
                b2^=b1&carry
                b1^=carry
            eq2=~(b2^d2)
            eq1=~(b1^d1)
            tight=eq2&eq1&~(b0^d0)
            bad=(~b2&d2)|(eq2&~b1&d1)|(eq2&eq1&~b0&d0)
            coeff=sum(sign*reciprocal[1+(tight&mask).bit_count()]
                      for mask,sign in tests if not bad&mask)
            if coeff:
                coeff*=factorial(j)//prod(factorial(c) for c in Counter(chosen).values())
                yield chosen,coeff,(b0,b1,b2)


def formulas(k):
    assert 1<=k<=5
    scale,reciprocal=scaled_reciprocals(k)
    unweighted,weighted=Counter(),Counter()
    for types,u,marks in mark_orbits(k):
        free=tuple(x for x in types if not x&u)
        allowed=sum(1<<x for x in types)
        attachments=Counter()
        for a in types:
            h=len(free)+sum(not (x&a) for x in free)
            attachments[h]|=1<<a
        for chosen,coeff,(b0,b1,b2) in pinned_profiles(types,u,reciprocal):
            j=len(chosen)
            coeff*=marks
            unweighted[len(free),j]+=coeff
            classes=tuple(allowed & (b0 if p&1 else ~b0) & (b1 if p&2 else ~b1)
                          & (b2 if p&4 else ~b2) for p in range(j+1))
            for h,arows in attachments.items():
                weighted[h,j]+=coeff*sum((arows&cls).bit_count() << (j-p)
                                        for p,cls in enumerate(classes))
    return tuple({key:Fraction(value,scale) for key,value in terms.items() if value}
                 for terms in (unweighted,weighted))


def evaluate(terms,n,k):
    if n<k:
        return 0
    s=n-k
    count=comb(n,k)*sum(c*comb(s,j)*h**(s-j) for (h,j),c in terms.items() if j<=s)
    assert int(count)==count
    return int(count)


def pieces(L,tables):
    m=L-2
    previous=cubic_pieces(L)[1]
    out={}
    for k,(n,w) in tables.items():
        u=evaluate(n,m+1,k)-previous
        previous=evaluate(w,m,k)-u
        out[k]=(u,previous)
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-cover',type=int,choices=(4,5),default=5)
    output=parser.add_mutually_exclusive_group()
    output.add_argument('--terms',action='store_true')
    output.add_argument('--csv',action='store_true',help='write the power basis for covers of size 2 and up')
    args=parser.parse_args()
    cubic=formulas(3)
    assert cubic==family_formulas(3)
    tables={}
    for k in range(4,args.max_cover+1):
        tables[k]=formulas(k)
        if not args.csv:
            print(f'k={k}: '+', '.join(str(len(t)) for t in tables[k])+' terms',flush=True)
        if args.terms:
            for name,terms in zip(('N','W'),tables[k]):
                for (h,j),c in sorted(terms.items()):
                    print(k,name,h,j,c)
    if not args.csv:
        print('L | degree: (U coefficient, M coefficient)')
    known={8:{4:(0,0)},9:{4:(358326,17640),5:(0,0)},
           10:{4:(70951415,55007676),5:(642600,0)}}
    for L in range(3,11):
        row=pieces(L,tables)
        assert all(pair==known.get(L,{}).get(k,(0,0)) for k,pair in row.items())
        if not args.csv:
            print(L,row)
    if args.csv:
        out=writer(sys.stdout,lineterminator='\n')
        out.writerow(('cover','weight','base','pinned','coefficient'))
        for k,pair in {2:formulas(2),3:cubic,**tables}.items():
            for name,terms in zip(('N','W'),pair):
                for (h,j),c in sorted(terms.items()):
                    out.writerow((k,name,h,j,str(c)))


if __name__=='__main__':
    main()
