"""Pool two edge extensions at fixed intermediate cover. See the accompanying note.

Default: check both counting orders on small rows with no catalogue.
Optional: --collision-row FILE checks the pooled n=8 -> 10 -> 12 experiment.
FILE lists each triangle-free 10-vertex shape of alpha=5 once (others ignored).
"""
import argparse
from collections import Counter
from fractions import Fraction
from pathlib import Path

from ramsey_cover_union_mobius import shapes
from ramsey_iterated_edge_transfer import extend, families, graph
from ramsey_native_finish import graphs, orbit_size


def pair_count(family,e):
    return sum(sum(not x&y for y in family) for x in family if x.bit_count()==e)


def middle(source,m,c,d,e):
    """Return counts for the second +2 shift, by first shift and in total.

    d is the first root's degree at its insertion, e the second root's degree
    minus one. Endpoint labels are fixed; other neighbor labels are summed.
    """
    sums=Counter()
    for h in source:
        a,i,j=families(h)
        if m-a!=c:continue
        w=orbit_size(h);p=pair_count(j,e)
        nd=sum(row.bit_count()==d for row in h)
        sums['graphs']+=w;sums['p']+=w*p;sums['nd']+=w*nd;sums['joint']+=w*nd*p
        if not nd or not p:continue
        maxima=[t for t in i if t.bit_count()==a]
        for v,row in enumerate(h):
            if row.bit_count()!=d:continue
            for u in range(m):
                if row>>u&1:
                    edge=(1<<u)|(1<<v)
                    shift=1 if all(t&edge for t in maxima) else 2
                    sums[shift]+=w*p
    denom=m*(m-1)
    assert sums[1]+sums[2]==d*sums['joint']
    for shift in (1,2):
        sums[shift],r=divmod(sums[shift],denom);assert not r
    sums['pooled']=sums[1]+sums[2]
    # Prediction if the separate means could replace the product.
    sums['factorized']=Fraction(d*sums['nd']*sums['p'],denom*sums['graphs'])
    return sums


def forward(m,c,d,e):
    """Count from the first sources, without using their extension's degree histogram."""
    n=m-2;counts=Counter()
    for bgraph in shapes(n):
        a,ind,_=families(bgraph);b=n-a
        if c-b not in (1,2):continue
        w=orbit_size(bgraph)
        for x in ind:
            if x.bit_count()!=d-1:continue
            for y in ind:
                if x&y:continue
                h=extend(bgraph,x,y);a1,_,j=families(h)
                if m-a1==c:counts[c-b]+=w*pair_count(j,e)
    return counts


def pair_polynomial(left,right):
    p=Counter()
    for x in left:p[x.bit_count()]+=sum(not x&y for y in right)
    return p


def projection(m,c):
    # All four tests on the second pair. Use the first root's actual degree
    # distribution to compute the LHS; handle the missing isolated roots from
    # the smaller order without constructing an isolated-vertex extension.
    for a in (0,1):  # 0: all, 1: blockers
        for b in (0,1):
            lhs,S,Iso=Counter(),Counter(),Counter()
            for h in shapes(m):
                alpha,ind,j=families(h)
                if m-alpha!=c:continue
                f=(ind,j);p=pair_polynomial(f[a],f[b]);w=orbit_size(h)
                for e,count in p.items():
                    S[e]+=w*count
                    for d,vertices in Counter(row.bit_count() for row in h).items():
                        if d:lhs[e]+=Fraction(w*vertices*d*count,m*(m-1)*d)
            for h in shapes(m-1):
                alpha,ind,j=families(h)
                if m-1-alpha!=c:continue
                f=(ind,j);w=orbit_size(h)
                for offset,left,right in [(0,a,b),(1,0,b),(0,a,0)]:
                    for e,count in pair_polynomial(f[left],f[right]).items():
                        Iso[e+offset]+=w*count
            assert all((m-1)*lhs[e]==S[e]-Iso[e] for e in lhs.keys()|S.keys()|Iso.keys())


def weighted_collision():
    signatures=[];scores=[]
    for edges in ('ac ad be bf cg ch dg dh eg eh fg fh','ab ag bh ce cf cg de df dg eh fh gh'):
        source=graph(8,[(ord(x)-97,ord(y)-97) for x,y in edges.split()])
        _,ind,blockers=families(source)
        signatures.append([pair_polynomial(x,y) for x in (ind,blockers) for y in (ind,blockers)])
        by_degree=Counter()
        for x in ind:
            for y in ind:
                if x&y:continue
                a,_,j=families(extend(source,x,y))
                if a==5:by_degree[1+x.bit_count()]+=pair_count(j,1)
        scores.append(sum(Fraction(v,d) for d,v in by_degree.items()))
    assert signatures[0]==signatures[1] and scores==[13774,Fraction(82697,6)]
    return scores


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--collision-row',type=Path)
    args=parser.parse_args()
    if args.collision_row:
        with args.collision_row.open('rb') as f:
            out=middle(graphs(f,10),10,5,2,1)
        print(dict(out));return
    print('Equal four-polynomial inputs; weighted continuation scores:',*weighted_collision())
    for m in range(4,8):
        for c in range(1,m):
            hs=[h for h in shapes(m) if families(h)[0]==m-c]
            if not hs:continue
            projection(m,c)
            for d,e in ((1,0),(2,1),(3,2)):
                out=middle(hs,m,c,d,e);by_shift=forward(m,c,d,e)
                assert all(out[s]==by_shift[s] for s in (1,2)),(m,c,d,e)
                if (m,c,d,e)==(7,3,2,1):print('small example:',dict(out))
    print('Both first shifts and all four reciprocal-degree projections agree, m=4..7.')


if __name__=='__main__':main()
