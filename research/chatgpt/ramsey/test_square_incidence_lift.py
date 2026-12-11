"""External checks. No canonical source fixture or endpoint catalogue."""
from itertools import combinations
from ramsey_forward_constructor import initial_pair
from check_arm_footprint_capacity import grow
from check_flag_square_entry import extend_source
from check_square_incidence_lift import select_band,lift,outside_moments,triangle_pole_audit


def test_shared_incidence():
    edge=(0,1); pair=initial_pair(); five=grow(pair,2,edge,set()).graph
    g=grow(five,3,edge,set(range(len(pair)))).graph
    S=set(range(len(five))); V=set(range(len(g))); base=select_band(g,edge,S)
    triangle_pole_audit(g,base)
    # Count proof on the square, not on a selected host.
    c,u,cc,cu,uu=outside_moments(g,base)
    assert (c,u,cc,cu,uu)==(20,24,52,48,68)
    assert cc+2*cu+uu-10*(c+u)+25*9==1 and cc+cu==5*c
    # Reverse the direction of the inherited stage in the same old graph.
    mirror=[0,1,2,6,4,7,3,5]
    move=lambda W:{mirror[i] for i in W}
    assert all(move(g[i])==g[mirror[i]] for i in V)
    reflected=select_band(g,edge,move(S))
    assert reflected.band=={mirror[i]:move(B) for i,B in base.band.items()}
    assert base.band!=reflected.band
    for target,count in [((3,5),10),((4,4),36)]:
        h,z=lift(g,base,target); other,t=lift(g,reflected,target)
        assert all(len(tr.forced)==count and not tr.copies and not tr.defaults for tr in (z,t))
        if target==(3,5):assert h==grow(g,4,edge,S).graph
        # Distinct completions with fixed old names; transport them by the
        # old reflection and the (unique) identities given by old contacts.
        assert {frozenset(s&V) for s in h[len(V):]}!={frozenset(s&V) for s in other[len(V):]}
        P=mirror.copy()
        for s in h[len(V):]:
            j,=[j for j in range(len(V),len(other)) if other[j]&V==move(s&V)]
            P.append(j)
        assert all({P[j] for j in r}==other[P[i]] for i,r in enumerate(h))
        _,matrix,_=extend_source(h,S,V,target)
        assert set(matrix)==set(combinations(range(24),2))


if __name__=='__main__':
    test_shared_incidence(); print('Shared band, moment obstruction, reflection, 10/36 forced links and both order-24 runs passed.')
