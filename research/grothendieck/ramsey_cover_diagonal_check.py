"""Test the inside-root diagonal without deriving any pinned terms.

j=0: every nonempty test V fails on a singleton (no pins). Only V=empty
survives in the union inversion, with sign (-1)^|U|. Fix the root; build
its marked graph from H on the other k-1 vertices and an independent
neighborhood D. Keep the root degree e separate when testing cancellation.
"""
import argparse
from collections import Counter
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from ramsey_cover_support_prediction import counts_after_deletion, visit
from ramsey_cover_union_mobius import independent_masks, shapes
from ramsey_native_finish import orbit_size
from ramsey_root_cover_power_basis import load_bases


def diagonal(k):
    sums=Counter();possible=set()
    for h in shapes(k-1):
        i=counts_after_deletion(h);weight=orbit_size(h)
        for d in independent_masks(h):
            e=d.bit_count()
            for u,a in enumerate(i):
                w=-weight if u.bit_count()%2 else weight
                # u excludes the distinguished root. Adding the root to u
                # reverses the sign and removes all free types meeting it.
                b=i[u|d]
                sums[a,b,e]+=w;sums[a,0,e]-=w
                possible.update(((a,b),(a,0)))
    return {p:c for p,c in sums.items() if c},possible


def check_to_ten(reference_eight):
    # Predict the pairs independently of the signed coefficient calculation.
    levels=[set() for _ in range(10)];inputs=[]
    for n in range(8):
        for g in shapes(n):
            visit(list(independent_masks(g)),counts_after_deletion(g),n,2 if n==7 else 0,levels)
            if n==7:inputs.append(' '.join(map(str,(orbit_size(g),*g))))
    src=Path(__file__).with_name('ramsey_cover_diagonal_kernel.rs')
    with TemporaryDirectory() as tmp:
        exe=Path(tmp)/('diagonal.exe' if os.name=='nt' else 'diagonal')
        subprocess.run(['rustc','-O','-C','overflow-checks=yes',src,'-o',exe],check=True)
        text=subprocess.check_output([exe],input='\n'.join(inputs)+'\n',text=True)
    tables={k:{} for k in (8,9,10)}
    for line in text.splitlines():
        k,a,b,e,c=map(int,line.split());tables[k][a,b,e]=c
    assert tables[8]==reference_eight
    for k,sums in tables.items():
        pos=set.union(*levels[:k]);possible=pos|{(a,0) for a,b in pos}
        support={(a,b) for a,b,e in sums}
        assert support<=possible
        print(f'k={k}: {len(possible)} candidates, {len(support)} survivors; missing: {sorted(possible-support)}')
    return tables


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through-ten',action='store_true',help='check both later diagonals (requires rustc)')
    args=parser.parse_args();ref=load_bases()
    for k in range(1,9):
        sums,possible=diagonal(k)
        if k in ref:
            assert sums=={(a,b,e):c for (j,a,b,e),c in ref[k].inside.items() if j==0}
        surviving={(a,b) for a,b,e in sums}
        print(f'k={k}: {len(possible)} candidates, {len(surviving)} survivors; missing: {sorted(possible-surviving)}')
    if args.through_ten:check_to_ten(sums)
