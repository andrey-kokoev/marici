"""Source matrices are fixtures only. No known continuation supplies a write."""
from itertools import combinations
from check_batch_contact_repairs import branch
from check_flag_square_entry import entry_row,extend_source


def moved(g,perm):
    h=[set() for _ in g]
    for i,row in enumerate(g): h[perm[i]]={perm[j] for j in row}
    return h


def test_flag_entries():
    S=set(range(5)); A=set(range(8))
    for n,t in [(13,(3,5)),(17,(4,4))]:
        g=branch(n); V=set(range(n))
        row,(layers,left,squares)=entry_row(g,S,A,t)
        assert layers==[S,{6} if n==13 else {5,6,7}]
        assert left==({(8,9,10,12)} if n==13 else {(8,9,10),(9,11,16)})
        assert set(squares)==({8} if n==13 else {8,9})
        assert row==({0,1,2,3,4,6,8} if n==13 else V-set(range(10)))
        c,h,free=extend_source(g,S,A,t)
        assert set(h)==set(combinations(range(24),2))
        # The following old-graph automorphism preserves A but changes
        # the row. Therefore A alone cannot select this particular row
        # equivariantly. Supplying the moved S restores equivariance.
        p=([6,5,3,0,7,4,2,1,10,12,9,11,8] if n==13 else
           [3,7,6,2,5,1,0,4,16,9,11,8,13,15,12,14,10])
        move=lambda W:{p[i] for i in W}
        assert moved(g,p)==g and move(A)==A and move(row)!=row
        assert entry_row(g,move(S),A,t)[0]==move(row)
        # Also test arbitrary relabeling of the full output. Before the
        # final chart, all provisional names follow their source roles.
        p=list(reversed(range(n))); d,h2,free2=extend_source(moved(g,p),move(S),move(A),t)
        p+=list(range(n,24)); assert (p[c.p],p[c.q])==(d.p,d.q)
        # Final entrant names follow missed copies, not sorted old labels.
        if c.copies:
            # Regression fixture: the marked 13-source enters its final
            # chart at 19. This offset is not an input to extend_source.
            assert n==13
            for i,v in enumerate(c.copies,19): p[i]=19+d.copies.index(p[v])
        perm_edge=lambda e:tuple(sorted((p[e[0]],p[e[1]])))
        assert h2=={perm_edge(e):b for e,b in h.items()}
        assert free2=={perm_edge(e) for e in free}


if __name__=='__main__':
    test_flag_entries(); print('Both flag entries, missing-seed obstructions and complete transported outputs passed.')
