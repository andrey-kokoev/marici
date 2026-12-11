"""External checks. No source fixture or endpoint catalogue needed."""
from itertools import combinations
from ramsey_forward_constructor import initial_pair,two_arm_step
from check_square_source_growth import shared_square,spoke_layer,complementing_turn,run


def move(g,p):
    out=[set() for _ in p]
    for i,row in enumerate(g): out[p[i]]={p[j] for j in row}
    return out


def test_square_chain():
    five,_=two_arm_step(initial_pair()); edge=(0,1)
    eight,C,U=shared_square(five,edge)
    former,_=two_arm_step(five)
    assert sorted(map(len,former))!=sorted(map(len,eight))
    a=spoke_layer(eight,C,U); b,proof=complementing_turn(eight,C,U)
    assert len(a)==13 and {len(r) for r in a}=={4}
    assert len(b)==17 and {len(r) for r in b}=={8}
    assert {(d,v) for d,v,_ in proof}=={(6,False),(2,True)}
    # Move the five and the directed seed edge, including their orientation.
    p=[4,2,1,0,3]; G=move(five,p); E=tuple(p[i] for i in edge)
    for via in ((3,5),(4,4)):
        _,h,free=run(five,edge,via); _,k,free2=run(G,E,via)
        assert set(h)==set(combinations(range(24),2))
        P=p+list(range(5,24)); key=lambda e:tuple(sorted(P[i] for i in e))
        assert {key(e):v for e,v in h.items()}==k and {key(e) for e in free}==free2


if __name__=='__main__':
    test_square_chain(); print('Both sources, chord deductions and transported pair-to-24 runs passed.')
