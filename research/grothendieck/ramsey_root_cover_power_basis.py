"""Reusable root-degree formulas at fixed cover size.

For each marked graph H, the union expansion of 4411 gives terms
    b * z**j / j! * product(lambda[S]**c[S]) * exp(z*sum_free(lambda[S])).
Here c pins j<=k outside vertices and all other types are free.

If the root is in the mark, substitute lambda[S]=t when S meets the root,
else 1, and multiply by t**deg_H(root). This gives z**j t**e exp(z*(a+b*t)).
Summing over all marked vertices and dividing by k selects a specified one.

If the root is outside the mark with type S, differentiate by lambda[S],
set lambda=1, and divide by z. This distinguishes one outside label from a
count, leaving the EGF on the other outside labels. A pinned root lowers j
by one and contributes c[S]/j in the divided-power basis. A free root
leaves j unchanged. In both cases t**|S| records its degree.

Run with --csv to derive and write the reusable basis for covers 0 through 7.
Use --check-six or --check-seven to rebuild and compare those terms (requires rustc).
Use --cell L d k to evaluate the checked-in reusable basis without deriving it again.
"""
import argparse
from collections import Counter
from csv import DictReader, writer
from dataclasses import dataclass
from fractions import Fraction
from math import comb, lcm
from pathlib import Path
import sys

from ramsey_cover_union_mobius import mark_orbits, pinned_profiles, scaled_reciprocals


@dataclass(frozen=True)
class RootBasis:
    k: int
    max_pinned: int | None
    # Inside: (pinned labels, free nonneighbors, free neighbors, fixed degree).
    inside: dict[tuple[int, int, int, int], Fraction]
    # Outside: (pinned labels other than the root, free types, root degree).
    outside: dict[tuple[int, int, int], Fraction]

    def evaluate(self, L, d):
        assert 0<=d<L
        k=self.k
        if L<k:
            return 0
        s=L-k
        assert self.max_pinned is None or s<=self.max_pinned
        rooted=0
        if k:
            for (j,a,b,e),c in self.inside.items():
                remaining=s-j
                add=d-e
                if 0<=add<=remaining:
                    rooted+=c*comb(s,j)*comb(remaining,add)*a**(remaining-add)*b**add
            rooted*=comb(L-1,k-1)
        if s:
            outside=sum(c*comb(s-1,j)*h**(s-1-j)
                        for (j,h,degree),c in self.outside.items() if degree==d and j<s)
            rooted+=comb(L-1,k)*outside
        count=Fraction(rooted,comb(L-1,d))
        assert count.denominator==1 and count>=0
        return int(count)


def root_basis(k,max_pinned=None):
    assert 0<=k<=6 and (k<6 or max_pinned is not None)
    scale,reciprocal=scaled_reciprocals(k)
    small=lcm(*range(1,k+1))  # Cancels the c[S]/j denominators for a pinned root.
    inside,outside=Counter(),Counter()
    for types,u,marks in mark_orbits(k):
        free=tuple(x for x in types if not x&u)
        free_degrees=Counter(x.bit_count() for x in free)
        tset=set(types)
        vertices=[]
        for i in range(k):
            v=1<<i
            h_degree=sum((v|(1<<ell)) not in tset for ell in range(k) if i!=ell)
            free_neighbors=sum(bool(x&v) for x in free)
            vertices.append((v,h_degree,len(free)-free_neighbors,free_neighbors))
        for chosen,weight,(b0,b1,b2) in pinned_profiles(types,u,reciprocal,max_pinned=max_pinned):
            j=len(chosen)
            weight*=marks
            for v,h_degree,a,b in vertices:
                rp=(b0>>v&1)+2*(b1>>v&1)+4*(b2>>v&1)
                inside[j,a,b,h_degree+rp]+=weight
            for degree,num in free_degrees.items():
                outside[j,len(free),degree]+=weight*small*num
            if j:
                for x in chosen:
                    outside[j-1,len(free),x.bit_count()]+=weight*(small//j)
    return RootBasis(k,max_pinned,
        {key:Fraction(c,scale*k) for key,c in inside.items() if c},
        {key:Fraction(c,scale*small) for key,c in outside.items() if c})


def load_bases(path=None):
    path=Path(path) if path else Path(__file__).with_suffix('.csv')
    records={}
    with path.open(newline='') as f:
        for row in DictReader(f):
            k,j,h,b,d=(int(row[field]) for field in ('cover','pinned','base','linear','degree'))
            inside,outside=records.setdefault(k,({},{}))
            value=Fraction(row['coefficient'])
            if row['root']=='inside':
                assert (j,h,b,d) not in inside
                inside[j,h,b,d]=value
            else:
                assert row['root']=='outside' and b==0 and (j,h,d) not in outside
                outside[j,h,d]=value
    return {k:RootBasis(k,None,i,o) for k,(i,o) in records.items()}


def audit(bases):
    root=Path(__file__).parent
    with (root/'ramsey_small_cover_table.csv').open(newline='') as f:
        for r in DictReader(f):
            L,d=int(r['labels']),int(r['degree'])
            counts=list(map(int,r['cover_coefficients'].split(';')))
            for k,basis in bases.items():
                assert basis.evaluate(L,d)==(counts[k] if k<len(counts) else 0),(L,d,k)
    if 7 in bases:
        # At L=12, alpha=5 is cover size seven. Check every possible root
        # degree against the separate signed counts, including the zero tail.
        with (root/'ramsey_signed_exact5.csv').open(newline='') as f:
            row=next(r for r in DictReader(f) if r['labels']=='12')
        for d in range(12):
            assert bases[7].evaluate(12,d)==int(row.get(f'd{d}_a5',0)),(12,d,7)
        with (root/'ramsey_d6_native.csv').open(newline='') as f:
            row=next(r for r in DictReader(f) if r['labels']=='13')
        assert bases[7].evaluate(13,6)==int(row['x6'])
    # Also test later rows that used a separate smaller-source calculation.
    for name,d,a in (('ramsey_saturated_exact7.csv',7,7),('ramsey_d6_native.csv',6,7)):
        with (root/name).open(newline='') as f:
            for r in DictReader(f):
                L=int(r['labels'])
                k=L-a
                value=r.get('predicted') or r['x7']
                if value and k in bases:
                    basis=bases[k]
                    if basis.max_pinned is None or L-k<=basis.max_pinned:
                        assert basis.evaluate(L,d)==int(value),(L,d,k)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    output=parser.add_mutually_exclusive_group()
    output.add_argument('--csv',action='store_true')
    output.add_argument('--cell',type=int,nargs=3,metavar=('L','d','k'))
    parser.add_argument('--check-six',action='store_true')
    parser.add_argument('--check-seven',action='store_true')
    args=parser.parse_args()
    if args.cell:
        L,d,k=args.cell
        if not (0<=d<L and 0<=k<=7):
            parser.error('Use 0 <= d < L and 0 <= k <= 7 for cached evaluation.')
        print(load_bases()[k].evaluate(L,d))
        return
    bases={k:root_basis(k) for k in range(6)}
    if args.csv or args.check_six:
        from ramsey_six_cover_basis import build
        six=build()
        bases[6]=RootBasis(6,None,six.inside,six.outside)
    else:
        bases[6]=load_bases()[6]
    if args.csv or args.check_seven:
        from ramsey_seven_cover_basis import build_seven
        seven=build_seven()
        bases[7]=RootBasis(7,None,seven.inside,seven.outside)
    else:
        bases[7]=load_bases()[7]
    if not args.csv:
        assert bases==load_bases()
    audit(bases)
    if args.csv:
        out=writer(sys.stdout,lineterminator='\n')
        out.writerow(('cover','root','pinned','base','linear','degree','coefficient'))
        for k,basis in bases.items():
            if basis.max_pinned is not None:
                continue  # This export contains only full reusable bases.
            for fields,c in sorted(basis.inside.items()):
                out.writerow((k,'inside',*fields,c))
            for (j,h,d),c in sorted(basis.outside.items()):
                out.writerow((k,'outside',j,h,0,d,c))
    else:
        for k,basis in bases.items():
            mode='' if basis.max_pinned is None else f' (at most {basis.max_pinned} pinned)'
            print(f'k={k}: {len(basis.inside)} inside, {len(basis.outside)} outside terms{mode}')
        print('Cover table and later smaller-source counts agree.')
        print('L=12, d=7, k=5:',bases[5].evaluate(12,7))


if __name__=='__main__':
    main()
