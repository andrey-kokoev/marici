"""Recover the ordered comparison from the signed order-seven state alone."""
from itertools import permutations
from check_second_pga_incidence_return import initial_pair,two_arm_step,shared_square


def read_comparison(first, mark):
    tail,head=mark
    if head not in first[tail]: raise ValueError('not a first-sign mark')
    leaf,=[v for v,r in first.items() if len(r)==1]
    x,=first[leaf]
    ends=first[x]-{leaf}
    if len(ends)!=2 or tail not in ends: raise ValueError('mark does not orient the pair')
    other,=ends-{tail}
    return tail,other


def audit():
    seed,_=two_arm_step(initial_pair());g,_,_=shared_square(seed,(0,1))
    V=set(range(7));first={i:g[i]&V for i in V};mark=(0,1)
    # Forward comparison, independently read on the old seed path.
    via,=seed[mark[0]]-{mark[1]};end,=seed[via]-{mark[0]};want=(mark[0],end)
    for perm in permutations(range(7)):
        moved={perm[i]:{perm[j] for j in r} for i,r in first.items()}
        assert read_comparison(moved,tuple(perm[i] for i in mark))==tuple(perm[i] for i in want)
    swap=(2,4,0,3,1,5,6)
    assert all({swap[j] for j in r}==first[swap[i]] for i,r in first.items())
    assert read_comparison(first,(swap[0],swap[1]))==want[::-1]
    print('recovered',want,'in all 5040 relabelings; unmarked symmetry exchanges the ends')

if __name__=='__main__':audit()
