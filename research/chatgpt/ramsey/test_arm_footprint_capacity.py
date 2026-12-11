"""External checks of the capacity selector; expected rows never select a write."""
from itertools import combinations
from check_arm_footprint_capacity import grow
from check_square_source_growth import complementing_turn
from check_flag_square_entry import extend_source
from ramsey_forward_constructor import initial_pair,forward_stages


def move_graph(g,P):
    h=[set() for _ in g]
    for i,r in enumerate(g):h[P[i]]={P[v] for v in r}
    return h


def test_growth():
    edge=(0,1); earlier=set(); g=initial_pair(); graphs=[g]
    for k,want_m,want_open in [(2,2,0),(3,2,0),(4,4,8)]:
        step=grow(g,k,edge,earlier)
        assert (step.arms,step.open_before_orientation)==(want_m,want_open)
        # A partial stage and its directed roles are transported together.
        P=list(reversed(range(len(g))))
        moved=grow(move_graph(g,P),k,tuple(P[i] for i in edge),{P[i] for i in earlier})
        n=len(g); newP=P+[n]
        for F in step.footprints:
            ft={P[i] for i in F};newP.append(n+1+moved.footprints.index(ft))
        assert move_graph(step.graph,newP)==moved.graph
        earlier=set(range(n));g=step.graph;graphs.append(g)
    assert graphs[:3]==list(forward_stages(3,4,2))
    assert step.oriented_contact==(1,3)
    eight=graphs[2]; seed=set(range(len(graphs[1]))); stage=set(range(len(eight)))
    # Read the square frame from the marked edge in the generated eight.
    a,u=edge; corners={i for i in stage if len(eight[i])==3}
    b,=eight[a]&corners&seed; c,=(eight[b]&corners)-{a}; d,=corners-{a,b,c}
    C=(a,b,c,d); U=tuple(next(iter(eight[v]-corners)) for v in C)
    diagonal,_=complementing_turn(eight,C,U)
    for h,via in [(graphs[-1],(3,5)),(diagonal,(4,4))]:
        _,matrix,_=extend_source(h,seed,stage,via)
        assert set(matrix)==set(combinations(range(24),2))
    # Negative control: all thirteen vertices are tight at the next step.
    # Five arms are impossible (13>5); four are impossible (13>2+2*4).
    try:grow(graphs[-1],5,edge,stage)
    except ValueError as e: assert 'one-short pole' in str(e)
    else: raise AssertionError('unsupported pole capacity accepted')


if __name__=='__main__':
    test_growth();print('Common arm counts 2, 2, 4; relabeling, both full routes and the next-step obstruction passed.')
