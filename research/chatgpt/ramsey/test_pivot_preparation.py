"""External checks of preparation gates, local writes, and label transport."""
from check_cone_transversal import build as cone_prefix
from check_frontier_capacity import state as path_prefix
from check_pivot_preparation import marks, prepare
from check_pivot_reservation_write import charts, write_batch
from check_seed_copy_batch import append


def check_route(reference, start, kinds):
    assert len(reference)==start+len(kinds)
    for n in range(start):
        V=set(range(n))
        assert not list(marks([r&V for r in reference[:n]])), n
    V=set(range(start)); g=[r&V for r in reference[:start]]
    perm={i:start-1-i for i in V}
    def move(S): return {perm[i] for i in S}
    moved=[set() for _ in g]
    for i,r in enumerate(g): moved[perm[i]]=move(r)
    for kind in kinds:
        assert not list(charts(g))
        m,row,free=prepare(g); d,out,other=prepare(moved)
        assert m.kind==d.kind==kind and perm[m.source]==d.source
        assert move(m.witness)==d.witness and move(m.meet)==d.meet and move(m.miss)==d.miss
        assert move(free)==other and move(row)==out
        n=len(g); perm[n]=n; append(g,row); append(moved,out)
        assert row==reference[n]&set(range(n))
    assert g==reference and not list(marks(g)) and not list(marks(moved))
    for h in (g,moved):
        _,matrix,_=write_batch(h)
        assert 1+max(j for _,j in matrix)==24


def test_live_routes():
    check_route(cone_prefix()[0],17,['outer copy','rim'])
    check_route(path_prefix(),19,['path'])


if __name__=='__main__':
    test_live_routes(); print('Preparation gates, writes, transport, and final batches passed.')
