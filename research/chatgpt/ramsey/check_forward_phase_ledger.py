"""Audit actual batch writer calls. Check sizes against unordered new links;
measure pin/deduction/default at finish, separately from the final wire."""
import ramsey_forward_constructor as init, check_square_source_growth as sq, check_source_boundary_write as bd, check_pivot_reservation_write as end
from check_flag_square_entry import entry_row
from check_pivot_preparation import marks,prepare
from ramsey_batch_links import wire_footprints
from itertools import combinations

def wire(g,rs,target):
    H,t=wire_footprints(g,rs,target);n=len(g);b=len(rs);counts=(len(t.forced),len(t.copies),len(t.defaults));assert sum(counts)==b*(b-1)//2
    print('batch',n,b,n*b,counts,'first per old footprint',[len(r) for r in rs]);
    if n==14:
        for e,(color,q) in sorted(t.forced.items()):print('internal',e,color,'witness',q)
        print('copies',t.copies,'defaults',t.defaults)
    return H,t

def audit(via):
    p,_=init.two_arm_step(init.initial_pair());g,C,U=init.shared_square(p,(0,1));A=set(range(8));S=set(range(5));g=sq.spoke_layer(g,C,U) if via==(3,5) else sq.complementing_turn(g,C,U)[0];r,(layers,needs,squares)=entry_row(g,S,A,via);print('entry',len(g),'layer sizes',list(map(len,layers)),'square contacts',len(squares),'first',len(r));g=bd.source_step(bd.append_rows(g,[r]),earlier=A)
    while list(marks(g)):
        m,r,free=prepare(g);fixed=len(m.meet|m.miss);print('prep',len(g),m.kind,'fixed/deduced/copied',fixed,len(g)-fixed-len(free),len(free));g=bd.append_rows(g,[r])
    n=len(g);c=end.select(g);V,f=end.chart_pins(g,c);E=[e for e in combinations(V,2) if e not in f];z=end.implications(end.constraints(V,f),E,{});oldnew=[(i,j) for i in range(n) for j in V[n:]];print('finish',n,'contacts fixed/deduced/default',sum(e in f for e in oldnew),sum(e in z for e in oldnew),sum(e not in f and e not in z for e in oldnew),'internal already deduced',sum(i>=n for i,j in z));end.write_chart(g,c)
if __name__=='__main__':
    for mod in (init,sq,bd,end):mod.wire_footprints=wire
    for via in ((3,5),(4,4)):print('route',via);audit(via)
