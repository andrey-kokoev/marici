"""Generate the all-degree cover table on labels 3..10.

Compile ramsey_r37_orbit_prefix.rs with rustc -O, then pipe
    ramsey_r37_orbit_prefix 9 11 --source-prefix | python ramsey_small_cover_table.py
The sources must include every triangle-free shape at orders 0 through 9.
The degree-graded finish formula supplies each cell; no child census is used.
"""
from collections import Counter, defaultdict
from csv import writer
from math import comb
import sys

from ramsey_fixed_outside_polynomials import finish_polynomial, load_basis
from ramsey_native_finish import at_most, graphs, independent_sets, orbit_size


def main():
    sources=defaultdict(list)
    for line in sys.stdin.buffer:
        line=line.strip()
        if line:
            m=line[0]-63
            g=next(graphs([line],m))
            rows=independent_sets(g)
            sources[m].append((rows,max(x.bit_count() for x in rows),orbit_size(g)))
    assert set(sources)==set(range(10))
    basis=load_basis()
    out=writer(sys.stdout,lineterminator='\n')
    out.writerow(('labels','degree','cover_coefficients'))
    for L in range(3,11):
        total=Counter()
        for d in range(L):
            m=L-1-d
            cell=Counter()
            if d>m and m<=4:
                cell.update({L-a:n for a,n in finish_polynomial(basis,m,d).items()})
            else:
                for ind,b,w in sources[m]:
                    if d<=1:
                        cell[L-b-1]+=w*len(ind)**d
                        continue
                    previous=0
                    for k in range(max(d,b+1),max(d+b,b+1)+1):
                        current=at_most(ind,b,d,k)
                        cell[L-k]+=w*(current-previous)
                        previous=current
                    assert previous==len(ind)**d
            for j,n in cell.items():
                total[j]+=comb(L-1,d)*n
            highest=max(j for j,n in cell.items() if n)
            out.writerow((L,d,';'.join(str(cell[j]) for j in range(highest+1))))
        if L in sources:
            direct=Counter()
            for _,b,w in sources[L]:
                direct[L-b]+=w
            assert total==direct


if __name__=='__main__':
    main()
