"""Inject a small triangle-free module J by joining an independent part A to
an independent deletion set of an old pair x,y. Output invertible safe transfer
matrices for deletions in J, or deleting the old marked set as well.
"""
from ramsey_cover_union_mobius import shapes,independent_masks
from ramsey_cover_support_prediction import counts_after_deletion
import sys


def main(nmax):
    for n in range(1,nmax+1):
        found={}
        for g in shapes(n):
            ranks=counts_after_deletion(g);ind=independent_masks(g)
            for A in ind:
                p=ranks[A];q=ranks[0]-p
                # A module vertex outside the join keeps its old degree;
                # old module twins with the same mark remain twins. A=0
                # is a disjoint union, whether or not J itself is connected.
                easy=(not A or any(not(A>>u&1) and d.bit_count()<=2 for u,d in enumerate(g)) or
                      len({(d,A>>u&1) for u,d in enumerate(g)})<n)
                for Q in ind:
                    r=ranks[A|Q];s=ranks[Q]-r
                    for j,k in [(r,s)]+([(0,ranks[Q])] if not A&Q else []):
                        if p*k!=q*j:found[p,q,j,k]=easy or found.get((p,q,j,k),False)
        for vals,easy in sorted(found.items()):print(n,int(easy),*vals)


if __name__=='__main__':main(int(sys.argv[1]))
