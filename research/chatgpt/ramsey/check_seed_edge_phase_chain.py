"""Follow a seed link into a batch and the next preparation mark; compare
with changing only that copied link AFTER the batch has finished."""
from itertools import combinations
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from check_square_source_growth import spoke_layer
from check_flag_square_entry import entry_row
from check_source_boundary_write import append_rows,source_step
from ramsey_batch_links import wire_footprints
from check_pivot_preparation import pentagon_bags,marks,prepare
from check_companion_side_growth import constraints
seed=initial_pair();assert seed==[{1},{0}];p,_=two_arm_step(seed);eight,C,U=shared_square(p,(0,1));g=spoke_layer(eight,C,U);row,_=entry_row(g,set(range(5)),set(range(8)),(3,5));g=append_rows(g,[row]);h=source_step(g,earlier=set(range(8)));W=set(range(14));replay,tr=wire_footprints(g,[s&W for s in h[14:]],(4,5));assert replay==h and tr.copies[15,16]==(True,{(13,1,0)})
for on in [True,False]:
    z=[s.copy() for s in h];
    if not on:z[15].remove(16);z[16].remove(15)
    assert not constraints(range(17),{(i,j):j in z[i] for i,j in combinations(range(17),2)})
    bags=pentagon_bags(z,z[13]);ms=list(marks(z));print(on,sorted(sorted(b) for b in bags),ms)
    if on:
        mark,r,_=prepare(z);assert len(ms)==1 and mark.kind=='outer copy' and mark.source==7;print('new first contacts',sorted(r))
    else:assert not bags and not ms
