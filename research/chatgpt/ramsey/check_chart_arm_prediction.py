"""Predict a finish contrast before writing. The source roles are the arms
meeting BOTH chart copies. The late roles are the entrant that misses the
later copy and the common seat reserved for the cover. Test every directed
seed and both square senses, aligning generated arms by corner. These are
symmetry controls, not independent families of parents."""
from itertools import combinations
from collections import Counter
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from check_square_source_growth import spoke_layer
from check_flag_square_entry import entry_row
from check_source_boundary_write import append_rows,source_step
from check_pivot_preparation import marks,prepare
from check_pivot_reservation_write import select,chart_pins,write_chart
p,_=two_arm_step(initial_pair());S=set(range(5));A=set(range(8));counts=Counter();words=set()
for tail in sorted(S):
    for head in sorted(p[tail]):
        eight,C,U=shared_square(p,(tail,head))
        for sign in [1,-1]:
            K=[C[(sign*i)%4] for i in range(4)];h=spoke_layer(eight,K,[U[(sign*i)%4] for i in range(4)]);order=[*range(8),*(8+K.index(c) for c in C),12];src=[{j for j,w in enumerate(order) if w in h[v]} for v in order];r,_=entry_row(src,S,A,(3,5));g=source_step(append_rows(src,[r]),earlier=A)
            while list(marks(g)):
                _,r,_=prepare(g);g=append_rows(g,[r])
            c=select(g);earlier,=set(c.copies)&A;later,=set(c.copies)-A;arms=sorted(g[c.q]&g[earlier]&g[later]);assert len(arms)==2 and set(arms)<=set(range(8,12));word=(g[arms[0]]^g[arms[1]])&A;words.add(tuple(sorted(word)))
            V,f=chart_pins(g,c);entr,=[x for x in V[len(g):] if f.get((earlier,x)) is True and f.get((later,x)) is False and f.get((c.q,x)) is False];cover,=c.covers;seat,=[x for x in V[len(g):] if f.get((c.q,x)) and f.get((c.p,x)) and f.get((cover[0],x))];
            _,m,_=write_chart(g,c);late=lambda x,y:{v for v in A if m[v,x]!=m[v,y]};assert late(entr,seat)==word;matches=[pair for pair in combinations(V[len(g):],2) if late(*pair)==word];counts[len(matches)]+=1
            if (tail,head)==(0,1):print(sign,'copies',c.copies,'common neighbors with center',arms,'prediction',sorted(word),'matching finish pairs',matches)
print('matches per chart',counts,'different labelled predictions',len(words))
