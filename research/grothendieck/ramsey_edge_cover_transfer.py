"""Edge deletion for exact cover counts. See ramsey_edge_cover_transfer.md.

The default check derives reusable attachment powers from marks of sizes 0–3
and compares the resulting cells with the saved ordinary power basis. With
--source-catalogue L k FILE, evaluate the same transfer using graph6 sources
of order L-2 (each triangle-free shape of cover k-1 or k-2 once). This second
method is a check; the power derivation does not use a source catalogue.
"""
import argparse
import gzip
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb, factorial, prod
from pathlib import Path

from ramsey_cover_union_mobius import mark_orbits
from ramsey_native_finish import graphs, independent_sets, orbit_size
from ramsey_root_cover_power_basis import load_bases


def source_row(L,k,source):
    n=L-2
    row=[0]*(n+1)
    for adj in source:
        ind=independent_sets(adj)
        alpha=max(x.bit_count() for x in ind)
        b=n-alpha
        if k-b not in (1,2):continue
        largest=[x for x in ind if x.bit_count()==alpha]
        blocking=[x for x in ind if all(x & z for z in largest)]
        weight=orbit_size(adj)
        # An ordered disjoint pair of blockers raises the cover size by two.
        # All other ordered disjoint pairs raise it by one.
        for family,sign in ((ind,1),(blocking,-1)) if k==b+1 else ((blocking,1),):
            for x in family:
                row[x.bit_count()]+=sign*weight*sum(not x&y for y in family)
    result=[]
    for e,total in enumerate(row):
        value,rem=divmod(total,comb(n,e));assert rem==0 and value>=0
        result.append(value)
    return result  # entry d-1, d>0


def transfer_basis(b):
    """Return powers for shift one and shift two. No L, d, or counts as inputs."""
    good,total=Counter(),Counter()
    for types,u,marks in mark_orbits(b):
        free=[x for x in types if not x&u];h=len(free)
        pinned=[x for x in types if x&u]
        for j in range(u.bit_count()+1):
            for pins in combinations_with_replacement(pinned,j):
                weight=marks*factorial(j)//prod(factorial(c) for c in Counter(pins).values())
                neighbors={t:sum(1<<(b+i) for i,s in enumerate(pins) if s&t)
                           for t in types if t&u==t}
                # Test only marked subsets inside V; then invert over V within U.
                tests=Counter();v=u
                while True:
                    candidates=[]
                    for t,nbr in neighbors.items():
                        if t&v!=t:continue
                        m=nbr.bit_count()-t.bit_count()
                        if m<0:break
                        if not m:candidates.append((((1<<b)-1)^t)|nbr)
                    else:
                        tests[tuple(candidates)]+=Fraction((-1)**((u^v).bit_count()),len(candidates))
                    if not v:break
                    v=(v-1)&u
                tests={cs:w*weight for cs,w in tests.items() if w}
                if not tests:continue
                # X and Y on the mark and pins. A free label has neither, X,
                # or Y as its color. No free label belongs to a candidate cover.
                arms=[]
                for a in types:
                    fx=sum(not s&a for s in free)
                    for p in range(1<<j):
                        if not any(p>>i&1 and s&a for i,s in enumerate(pins)):
                            x=a|(p<<b)
                            arms.append((x,fx,{cs for cs in tests if any(x&~c==0 for c in cs)}))
                all_weight=sum(tests.values())
                for x,fx,cx in arms:
                    e=x.bit_count()
                    for y,fy,cy in arms:
                        if x&y:continue
                        total[j,h+fy,fx,e]+=all_weight
                        # Either arm fits. The two witnesses need not be the same.
                        good[j,h+fy,0,e]+=sum(tests[cs] for cs in cx)
                        good[j,h,fx,e]+=sum(tests[cs] for cs in cy)
                        good[j,h,0,e]-=sum(tests[cs] for cs in cx&cy)
    return ({p:c for p,c in good.items() if c},
            {p:c-good[p] for p in total.keys()|good.keys() if (c:=total[p])!=good[p]})


def evaluate(b,terms,n,e):
    if b>n:return 0
    return comb(n,b)*sum(c*comb(n-b,j)*comb(n-b-j,e-i)*a**(n-b-j-e+i)*z**(e-i)
        for (j,a,z,i),c in terms.items() if 0<=e-i<=n-b-j)


def edge_cell(bases,L,d,k):
    assert 1<=d<L and k>=1
    n=L-2;e=d-1
    value=evaluate(k-1,bases[k-1][0],n,e)
    if k>=2:value+=evaluate(k-2,bases[k-2][1],n,e)
    result=Fraction(value,comb(n,e));assert result.denominator==1 and result>=0
    return int(result)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-catalogue',nargs=3,metavar=('L','k','FILE'))
    args=parser.parse_args()
    if args.source_catalogue:
        L,k,path=args.source_catalogue;L,k=int(L),int(k)
        opener=gzip.open if Path(path).suffix=='.gz' else open
        with opener(path,'rb') as f:print(source_row(L,k,graphs(f,L-2)))
        return
    ref=load_bases();bases={b:transfer_basis(b) for b in range(4)}
    for k in range(1,5):
        isolated=0
        for L in range(2,21):
            assert isolated==ref[k].evaluate(L,0)
            for d in range(1,L):
                cell=edge_cell(bases,L,d,k)
                assert cell==ref[k].evaluate(L,d),(L,d,k)
                isolated+=comb(L-1,d)*cell
    print('Edge transfer agrees at every degree, k=1..4 and L=2..20.')


if __name__=='__main__':main()
