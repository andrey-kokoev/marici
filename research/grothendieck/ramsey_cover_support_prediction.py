"""Predict the diagonal and interior inside-root support, not the coefficients.

For a free graph F and independent neighborhood D record (i(F), i(F-D)).
The row uses all F of order <= r-1. With a root that no free type meets,
use (i(F),0); in the interior only, F may then also have order r.
"""
from ramsey_cover_union_mobius import independent_masks, shapes
from ramsey_root_cover_power_basis import load_bases


def counts_after_deletion(g):
    full=(1<<len(g))-1
    ranks=[1]*(full+1)
    for s in range(1,full+1):
        bit=s&-s;rest=s^bit
        ranks[s]=ranks[rest]+ranks[rest&~g[bit.bit_length()-1]]
    return ranks[::-1]  # indexed by deleted, rather than retained, vertices


def visit(ind,h,n,left,levels):
    levels[n].update((h[0],h[d]) for d in ind)
    if not left:return
    bit=1<<n
    for nbr in ind:
        # Independent sets using the new vertex must avoid its neighbors.
        # Deleting the new vertex returns the old deletion count.
        avoid=[d for d in ind if not d&nbr]
        if left==1:
            a=h[0]+h[nbr]
            levels[n+1].update((a,h[d]+h[d|nbr]) for d in ind)
            levels[n+1].update((a,h[d]) for d in avoid)
        else:
            visit(ind+[d|bit for d in avoid],[v+h[d|nbr] for d,v in enumerate(h)]+h,
                  n+1,left-1,levels)


def main():
    ref=load_bases();levels=[set() for _ in range(10)]
    # Every graph on 8 or 9 vertices restricts to a shape on seven vertices.
    # Repeated representations do not matter: the output is a set of pairs.
    for n in range(8):
        for g in shapes(n):
            visit(list(independent_masks(g)),counts_after_deletion(g),n,2 if n==7 else 0,levels)
    positive=set()
    print('r  b=0  b>0  diagonal  interior')
    for r,level in enumerate(levels,1):
        positive.update(level)
        zero={(a,0) for a,b in positive}
        diag=positive|zero
        interior=diag|{(a+b,0) for a,b in level}
        for k,basis in ref.items():
            if k>=r:
                actual={(a,b) for j,a,b,e in basis.inside if k-j==r}
                assert actual==(diag if k==r else interior),(k,r)
        print(r,len(zero),len(positive),len(diag),len(interior))


if __name__=='__main__':main()
