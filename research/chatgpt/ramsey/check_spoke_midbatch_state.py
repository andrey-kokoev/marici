"""Trace the actual 14->17 call. Compare its remaining reserved role
with the normalized tails only after constructing the forward output."""
from check_square_source_growth import spoke_layer
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from check_flag_square_entry import entry_row
from check_source_boundary_write import append_rows,source_step,inherited_tip,pivot
from check_pivot_preparation import pentagon_bags
from check_cross_route_return import run
p,_=two_arm_step(initial_pair());eight,C,U=shared_square(p,(0,1));spoke=spoke_layer(eight,C,U);seed=set(range(5));early=set(range(8));row,_=entry_row(spoke,seed,early,(3,5));old=append_rows(spoke,[row]);z=pivot(old);tip=inherited_tip(old,early);bags=pentagon_bags(old,old[z]);h=source_step(old,earlier=early);_,m,_=run(p,(0,1),(3,5));assert len(old)==14 and len(h)==17 and all((j in h[i])==m[i,j] for i in range(17) for j in range(i+1,17));print('pivot',z,'tip',tip,'bags',sorted(sorted(s) for s in bags));print('batch rows on 14',[sorted(s&set(range(14))) for s in h[14:]],'pending row on 16',sorted(h[16]))
from check_six_spoke_row_origins import rows
N=old[z];pinned=N|{z};s,=[v for v in (0,1,2) if old[v]&N==h[16]&N];required={z}|(old[s]&N);print('pending source',s,'first among pinned',sorted(required),'nearest pin differences',[(16+i,sorted((r^required)&pinned)) for i,r in enumerate(rows) if len((r^required)&pinned)<=1]);print('role 20 changes: drop',sorted(h[16]-rows[4]),'add',sorted(rows[4]-h[16]))
for first in (False,True):
    rs=[r.copy() for r in rows];
    if first:rs[-1].add(2)
    print('2--21 first?',first,'distance to pending row',[(i+16,len(r^h[16])) for i,r in enumerate(rs)])
