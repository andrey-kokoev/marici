"""Inspect the production signed-closure table, BEFORE projecting it to
unconditional links. On the final row alone X->13 is feasible, so its
implications are not vacuous. Repeat with increasing chart prefixes, then
compare the actual internal writer's inputs/outputs to the full closure."""
from itertools import combinations
from check_finish_seat_necessity import parent
from check_pivot_reservation_write import select,chart_pins,constraints,wire_footprints,write_chart
from check_slot_implications import signed_closure

def audit():
    g=parent((4,4));c=select(g);V,pins=chart_pins(g,c);n=len(g);x=23
    for common in [(),(20,),(21,),(22,),(20,21),(20,22),(21,22),(20,21,22)]:
        W=sorted(set(range(n))|set(common)|{x});f={e:b for e,b in pins.items() if set(e)<=set(W)};edges=[e for e in combinations(W,2) if e not in f];index={e:i for i,e in enumerate(edges)};lit=lambda e,b:2*index[e]+int(b);cs=[tuple(lit(e,b) for e,b in cl) for cl,q in constraints(W,f)];L=2*len(edges);pre=signed_closure(L,cs,[]);assert pre is not None
        z={e:b for e in edges for b in (False,True) if pre[lit(e,b)]>>L&1};trigger=lit((13,x),True);conditional={i:b for i in (2,14,16,17) for b in (False,True) if pre[lit((i,x),b)]>>trigger&1};bits=lambda d:[d.get((i,x)) for i in (2,14,16,17,13)]
        if not common:
            asked=signed_closure(L,cs,[trigger]);assert asked is not None
            print('with trigger asserted explicitly',[(i,b) for i in (2,14,16,17) for b in (False,True) if asked[lit((i,x),b)]>>L&1])
        print('common',common,'conditional',conditional if z.get((13,x))!=False else 'antecedent ruled out','unconditional',bits(f|z),'fixed X contacts',sum((i,x) in (f|z) for i in range(n)))
    m=f|z;contacts=[{i for i in range(n) if m[i,j]} for j in V[n:]];h,tr=wire_footprints(g,contacts,(4,5));_,actual,free=write_chart(g,c);assert not free and actual==m;assert all((j in h[i])==b for (i,j),b in actual.items());print('final X first',sorted(contacts[-1]),'internal rederived',len(tr.forced),'copies/defaults',len(tr.copies),len(tr.defaults))
if __name__=='__main__':audit()
