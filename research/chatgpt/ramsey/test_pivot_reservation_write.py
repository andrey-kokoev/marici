"""Regression checks outside the writer. Run with Python or pytest."""
from check_pivot_reservation_write import charts, write_batch
from check_cone_transversal import build
from check_frontier_capacity import state


def check_prefix(g):
    n = len(g)
    # A compulsory pivot alone is not the gate. Its edge and tags must exist.
    for k in range(n):
        S = set(range(k))
        assert not list(charts([row&S for row in g[:k]])), k
    c, matrix, slack = write_batch(g)
    assert 1+max(j for _,j in matrix)==24
    # Reverse every old label, including the order of the two copies. Allow
    # new entrant names to move with the identity of the old copy they miss.
    perm = {i:n-1-i for i in range(n)}
    g2 = [set() for _ in g]
    for i,row in enumerate(g):
        g2[perm[i]] = {perm[j] for j in row}
    d, moved, free = write_batch(g2)
    assert (perm[c.p],perm[c.q])==(d.p,d.q)
    assert d.r==(None if c.r is None else perm[c.r])
    assert d.covers==tuple((perm[v],flag) for v,flag in c.covers)
    assert set(d.copies)=={perm[v] for v in c.copies}
    for j,v in enumerate(c.copies,n):
        perm[j] = n+d.copies.index(perm[v])
    for j in range(n+len(c.copies),24):
        perm[j] = j
    def transport(e):
        return tuple(sorted(perm[i] for i in e))
    assert moved=={transport(e):v for e,v in matrix.items()}
    assert free=={transport(e) for e in slack}


def test_both_routes():
    for g in (build()[0],state()):
        check_prefix(g)


if __name__=='__main__':
    test_both_routes()
    print('Both prefix gates and both full-matrix transport checks passed.')
