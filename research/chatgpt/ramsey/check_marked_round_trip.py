"""Replay both marked routes forwards and undo each batch on its image."""
from itertools import combinations
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from check_square_source_growth import spoke_layer,complementing_turn
from check_flag_square_entry import entry_row,append_rows,source_step,marks,prepare,write_batch


def round_trip(via,*,return_states=False):
    g,_=two_arm_step(initial_pair());edge=(0,1);seed=set(range(len(g)));history=[];orders=[len(g)]
    def record(name,h):
        nonlocal g
        old=set(range(len(g)));new=set(range(len(h)))-old
        assert new and all(h[i]&old==g[i] for i in old)
        # Old rows below are audit data, not input to the inverse.
        history.append((name,new,[r.copy() for r in g]));g=h;orders.append(len(g))
    h,C,U=shared_square(g,edge);record('square',h);eight=set(range(len(g)))
    record('source',spoke_layer(g,C,U) if via==(3,5) else complementing_turn(g,C,U)[0])
    row,_=entry_row(g,seed,eight,via);record('entry',append_rows(g,[row]))
    record('boundary',source_step(g,earlier=eight))
    while list(marks(g)):
        _,row,_=prepare(g);record('prepare',append_rows(g,[row]))
    _,m,_=write_batch(g);V=range(1+max(j for _,j in m));assert set(m)==set(combinations(V,2))
    record('finish',[{j for j in V if j!=i and m[tuple(sorted((i,j)))]} for i in V])
    endpoint=[r.copy() for r in g]
    for name,births,expected in reversed(history):
        g=[r-births for i,r in enumerate(g) if i not in births]
        assert g==expected,name
        orders.append(len(g))
    assert (C[0],U[0])==edge and set(range(len(g)))==seed
    if return_states:return g,(C[0],U[0]),endpoint
    return orders

if __name__=='__main__':
    for t in ((3,5),(4,4)):print(t,round_trip(t))
