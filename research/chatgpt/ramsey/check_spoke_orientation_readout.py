"""Test all directed pentagon seeds. Also intervene on the square sense,
fixing its first corner/spoke. The extra reversal is a control, not a step
of the spoke constructor. Align each new arm by its old corner."""
from itertools import combinations
from collections import Counter,defaultdict
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from check_square_source_growth import spoke_layer
from check_flag_square_entry import entry_row
from check_source_boundary_write import append_rows,pivot,inherited_tip,source_step
p,_=two_arm_step(initial_pair());S=set(range(5));A=set(range(8));counts=Counter();states=defaultdict(list)
for c in sorted(S):
    for u in sorted(p[c]):
        eight,C,U=shared_square(p,(c,u))
        for reflect in (False,True):
            perm=(0,3,2,1) if reflect else (0,1,2,3);corners=tuple(C[i] for i in perm);spokes=tuple(U[i] for i in perm)
            src=spoke_layer(eight,corners,spokes);order=list(range(8))+[8+corners.index(v) for v in C]+[12];src=[{j for j,w in enumerate(order) if w in src[v]} for v in order];row,_=entry_row(src,S,A,(3,5));g=append_rows(src,[row]);z=pivot(g);key=tuple(tuple(sorted(r)) for r in g)
            try:t=inherited_tip(g,A);out=source_step(g,earlier=A)
            except (ValueError,AssertionError) as err:
                counts[reflect,'stopped',str(err)]+=1;continue
            N=g[z];pending=out[16];sources=[s for s in S if pending&N==g[s]&N];assert len(sources)==1
            counts[reflect,'source is tail',sources[0]==c,'meets head',u in pending]+=1;states[key].append((c,u,reflect,z,t))
            if (c,u)==(0,1):print('reference sense',reflect,'pivot',z,'tip',t,'pending source',sources,'first on pivot neighborhood',sorted(N&pending),'entry row',sorted(row))
print('outcomes',counts,'distinct literal successful 14s',len(states),'opposite senses with identical 14',sum(len({x[2] for x in group})>1 for group in states.values()))
