"""Certify bases from residual mark graphs, without the power-coefficient sum.

At j=0 all fixed counts are zero. For a chosen union U, every nonempty
V subset U has a deficient singleton, so the alternating sum is (-1)^|U|.
We compare the number of even and odd unions for each candidate base.
"""
import argparse
from collections import Counter, defaultdict

from ramsey_cover_union_mobius import mark_orbits


def residual_histograms(k):
    counts,weights=defaultdict(Counter),defaultdict(Counter)
    for types,u,multiplicity in mark_orbits(k):
        free=[s for s in types if not s&u]
        r=k-u.bit_count()
        counts[len(free)][r]+=multiplicity
        for a in types:
            h=len(free)+sum(not s&a for s in free)
            weights[h][r]+=multiplicity
    return counts,weights


def parity_counts(hist,k):
    even=sum(n for r,n in hist.items() if (k-r)%2==0)
    odd=sum(n for r,n in hist.items() if (k-r)%2==1)
    return even,odd


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-cover',type=int,choices=range(1,8),default=5)
    parser.add_argument('--show-bases',action='store_true')
    args=parser.parse_args()
    previous_weighted=None
    for k in range(1,args.max_cover+1):
        counts,weights=residual_histograms(k)
        if previous_weighted is not None:
            assert set(previous_weighted)==set(counts)-{1}
        previous_weighted=weights
        for name,table in (('N',counts),('W',weights)):
            ties=[h for h,hist in table.items() if (p:=parity_counts(hist,k))[0]==p[1]]
            print(f'k={k} {name}: {len(table)-len(ties)}/{len(table)} bases certified; ties: {ties}')
            if args.show_bases:
                print(sorted(table))


if __name__=='__main__':
    main()
