"""External boundary, symmetry, and end-to-end checks. No solver."""
from itertools import combinations
from check_batch_contact_repairs import branch
from check_live_contact_guard import next_row
from check_source_boundary_write import source_step, inherited_tip, pivot, exterior_path
from check_seed_copy_batch import append
from check_pivot_preparation import marks, prepare
from check_pivot_reservation_write import write_batch


def first_prefix(n):
    g=branch(n)
    row,miss=next_row(g,n,n==13); assert miss is None
    append(g,row); return g


def renamed(g,perm):
    h=[set() for _ in g]
    for i,r in enumerate(g): h[perm[i]]={perm[j] for j in r}
    return h


def test_reflection():
    g=first_prefix(13); n=len(g); V=set(range(n)); seed=set(range(5)); earlier=set(range(8))
    P=list(range(n))
    for a,b in [(0,1),(3,4),(5,11),(6,8),(7,12),(9,10)]: P[a],P[b]=b,a
    assert renamed(g,P)==g and {P[i] for i in seed}==seed
    tip=inherited_tip(g,earlier); p=pivot(g); path=exterior_path(g,V-{p}-g[p])
    assert {v for v in path if len(g[v]&path)==1}=={tip,P[tip]}=={5,11}
    h=source_step(g,tip); N=g[p]; new=range(n,len(h))
    # Each added row's old contacts in N identify its position. Thus an
    # extension of P to this batch has no choice about the new identities.
    lifted=P.copy()
    for j in new:
        k,=[k for k in new if h[k]&N=={P[v] for v in h[j]&N}]; lifted.append(k)
    assert lifted[12]==7 and lifted[15]==16 and 12 in h[15] and 7 not in h[16]
    # Transport the input role, not a numerical tie-break. The reflected
    # write is isomorphic, but is a different batch relative to the old rows.
    mirror=source_step(g,P[tip]); assert renamed(h,P+list(new))==mirror
    assert source_step(g,inherited_tip(g,{P[i] for i in earlier}))==mirror


def test_paths():
    for n in (13,17):
        g=first_prefix(n); earlier=set(range(8)); h=source_step(g,earlier=earlier)
        perm=list(reversed(range(len(g))))
        assert renamed(h,perm+list(range(len(g),len(h))))==source_step(renamed(g,perm),earlier={perm[i] for i in earlier})
        while list(marks(h)):
            _,row,_=prepare(h); append(h,row)
        _,matrix,_=write_batch(h); assert set(matrix)==set(combinations(range(24),2))


if __name__=='__main__':
    test_reflection(); test_paths(); print('Reflection obstruction, transported writes, and both order-24 runs passed.')
