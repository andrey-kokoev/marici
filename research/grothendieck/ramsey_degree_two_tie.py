"""Degree-two tie in the pooled singleton-blocker term. Derivation in the .md note.

No maximum sets or extended graphs are needed by tie_parts. The separate
check reads the intermediate graphs backwards, using their actual blockers.
Optional --catalogues SMALL MIDDLE checks m=10,c=5 using r36_{9,10}.g6.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from ramsey_cover_union_mobius import shapes
from ramsey_iterated_edge_transfer import families, graph, losses
from ramsey_native_finish import graphs, independent_sets, orbit_size
from ramsey_pooled_edge_transfer import pair_count, pair_polynomial


def tie_parts(b, target=None):
    h=losses(b);a=h[-1];out=Counter()
    if target is not None and a!=target:return out
    # Bit i indexes an eligible nonedge with deletion loss exactly one.
    pairs=[1<<p|1<<q for p,q in combinations(range(len(b)),2)
           if not (b[p]>>q&1) and h[1<<p|1<<q]==1]
    n=len(pairs)
    if not n:return out
    blockers=[s for s in independent_sets(b) if h[s]]
    passmask={s:sum(1<<i for i,d in enumerate(pairs) if h[s|d]>=2) for s in blockers}
    avoid={s:sum(1<<i for i,d in enumerate(pairs) if not s&d) for s in blockers}
    predicted_numer=0
    for x in blockers:
        if x.bit_count()!=1:continue
        px=passmask[x]
        for y in blockers:
            if y&x:continue
            out['with v']+=(px & avoid[y]).bit_count()
            if h[y]>=2:out['strong']+=px.bit_count()
            else:
                out['weak']+=(px & passmask[y]).bit_count()
                predicted_numer+=px.bit_count()*passmask[y].bit_count()
    out['weak factorized']=Fraction(predicted_numer,n)
    return out


def smaller(source,m,c):
    sums=Counter()
    for b in source:
        parts=tie_parts(b,m-c)
        if any(parts.values()):
            w=orbit_size(b)
            for key,val in parts.items():sums[key]+=w*val
    return {key:Fraction(2*sums[key],m-1) for key in ('with v','strong','weak','weak factorized')}


def backwards(source,m,c):
    pooled=Counter()
    for g in source:
        a,ind,j=families(g)
        if m-a!=c:continue
        f=pair_count(j,1)
        if not f:continue
        # Distinct branches classified by whether actual maxima contain v.
        maximum=[s for s in ind if s.bit_count()==a];w=orbit_size(g)
        for v,row in enumerate(g):
            if row.bit_count()!=2:continue
            status={bool(s>>v&1) for s in maximum}
            branch='tie' if len(status)==2 else ('only in' if True in status else 'only out')
            pooled[branch]+=w*f
    return {key:Fraction(2*pooled[key],m*(m-1)) for key in ('tie','only in','only out')}


def check(small,mid,m,c):
    parts=smaller(small,m,c);branches=backwards(mid,m,c)
    assert branches['tie']==sum(parts[key] for key in ('with v','strong','weak'))
    return parts,branches


def collision():
    signatures=[];scores=[]
    for text in ('ae be bi cg ci df dh eh fg fi gh hi','ah bd bi cf ch de eg ei fg fi gh hi'):
        b=graph(9,[(ord(x)-97,ord(y)-97) for x,y in text.split()])
        a,i,j=families(b);h=losses(b)
        signatures.append((a,sorted(row.bit_count() for row in b),
            sum(s.bit_count()==2 and h[s]==1 for s in i),
            [pair_polynomial(l,r) for l in (i,j) for r in (i,j)]))
        p=tie_parts(b);scores.append(sum(p[k] for k in ('with v','strong','weak')))
    assert signatures[0]==signatures[1] and scores==[919,969]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalogues',nargs=2,type=Path,metavar=('SMALL','MIDDLE'))
    args=parser.parse_args()
    if args.catalogues:
        f,g=args.catalogues
        with f.open('rb') as s,g.open('rb') as m:p,b=check(graphs(s,9),graphs(m,10),10,5)
        print('parts:',p,'branches:',b,'weak correction:',p['weak']-p['weak factorized'])
        assert sum(b.values())==69822005840
        return
    collision()
    for m in range(4,8):
        for c in range(m):check(shapes(m-1),shapes(m),m,c)
    print('Tie formula agrees with direct blocker counts for every cover class, m=4..7.')


if __name__=='__main__':main()
