"""Test a proposed XOR on the eight before the finish writes its rows.
Use chart pins and [4,5] legality only. Project to named vertices for controls;
when deleting old vertices keep the original chart pins, do not reselect it."""
from itertools import combinations,product
from pysat.solvers import Solver
from check_marked_round_trip import initial_pair,two_arm_step,shared_square,spoke_layer,entry_row,append_rows,source_step,marks,prepare
from check_pivot_reservation_write import select,chart_pins
p,_=two_arm_step(initial_pair());g,C,U=shared_square(p,(0,1));A=set(range(8));g=spoke_layer(g,C,U);expected=(g[10]^g[11])&A
r,_=entry_row(g,set(range(5)),A,(3,5));g=source_step(append_rows(g,[r]),earlier=A)
while list(marks(g)):
    _,r,_=prepare(g);g=append_rows(g,[r])
c=select(g);V,pins=chart_pins(g,c);print('chart',c,'expected',sorted(expected));a,b=20,21

def test(W,release=frozenset()):
    fixed={e:c for e,c in pins.items() if e not in release}
    es={e:k for k,e in enumerate(combinations(sorted(W),2),1)};clauses=[[v if fixed[e] else -v] for e,v in es.items() if e in fixed]
    for n,on in [(4,True),(5,False)]:
        for q in combinations(sorted(W),n):
            edges=list(combinations(q,2))
            if all(fixed.get(e,on)==on for e in edges):clauses.append([(-1 if on else 1)*es[e] for e in edges if e not in fixed])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();forced=[];possible=[]
        for i in sorted(A):
            opts={u^v for u,v in product((0,1),repeat=2) if s.solve(assumptions=[es[i,a]*(2*u-1),es[i,b]*(2*v-1)])}
            assert int(i in expected) in opts
            if len(opts)==1:forced.append(i)
        if release:
            for i in sorted(A):
                for bits in product((0,1),repeat=4):
                    if sum(bits)%2 and s.solve(assumptions=[es[i,j]*(2*d-1) for j,d in zip((10,11,a,b),bits)]):
                        z=set(s.get_model());changed=[e for e in release if (es[e] in z)!=pins[e]];print('mismatch coordinate',i,'bits',bits,'changed old links',sorted(changed));return forced
            print('no mismatch')
        return forced
P=set(range(19));allv=set(V)
for name,W in [('pair alone',P|{a,b}),('all five',allv),('omit early pair',allv-{10,11}),('omit 10',allv-{10}),('omit 11',allv-{11})]:print(name,test(W))
for e in (10,11):print('release old spoke contacts',e,test(allv,{(i,e) for i in A}))
print('release both old rows on eight',test(allv,{(i,e) for i in A for e in (10,11)}))
for k in range(1,4):
 for extra in combinations([19,22,23],k):print('other new roles',extra,test(P|{a,b}|set(extra)))
