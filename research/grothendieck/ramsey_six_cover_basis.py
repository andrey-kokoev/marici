"""Build the complete six-cover basis. Run with --csv to emit this cover only.

Requires rustc. The native loop computes only j=5,6. Its rows use the same
union coefficients as pinned_profiles; Python applies orbit weights and the
inside (1/k) and pinned-outside (1/j) normalizations before combining terms.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from csv import writer
from fractions import Fraction
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from ramsey_cover_union_mobius import mark_orbits, scaled_reciprocals
from ramsey_root_cover_power_basis import RootBasis, audit, root_basis


def build():
    k=6
    scale,_=scaled_reciprocals(k)
    low=root_basis(k,max_pinned=4)
    inside,outside=Counter(low.inside),Counter(low.outside)
    jobs=[(u,sum(1<<x for x in types),marks) for types,u,marks in mark_orbits(k) if u.bit_count()>=5]
    with TemporaryDirectory() as tmp:
        exe=Path(tmp)/('six.exe' if os.name=='nt' else 'six')
        subprocess.run(['rustc','-O','-C','overflow-checks=yes',Path(__file__).with_name('ramsey_six_cover_tail.rs'),'-o',exe],check=True)
        def run(job):
            u,allowed,marks=job
            out=subprocess.check_output([exe,str(u),str(scale),str(allowed)],text=True)
            return marks,out
        with ThreadPoolExecutor(max_workers=min(8,os.cpu_count() or 1)) as pool:
            for marks,out in pool.map(run,jobs):
                for line in out.splitlines():
                    ty,j,a,b,e,w=map(int,line.split())
                    if ty==0:
                        inside[j,a,b,e]+=Fraction(w*marks,scale*k)
                    else:
                        outside[j,a,e]+=Fraction(w*marks,scale*(j+1 if ty==2 else 1))
    basis=RootBasis(k,None,{key:c for key,c in inside.items() if c},
                    {key:c for key,c in outside.items() if c})
    audit({k:basis})
    return basis


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv',action='store_true')
    args=parser.parse_args()
    b=build()
    if args.csv:
        out=writer(sys.stdout,lineterminator='\n')
        for fields,c in sorted(b.inside.items()):out.writerow((6,'inside',*fields,c))
        for (j,h,d),c in sorted(b.outside.items()):out.writerow((6,'outside',j,h,0,d,c))
    else: print('Verified:',len(b.inside),'inside terms and',len(b.outside),'outside terms')
