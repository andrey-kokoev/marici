"""Trace path witnesses into the compulsory-edge finish; change only the
unforced row-19 bits, before running the chart recognizer. No 24 input."""
from itertools import combinations
from check_marked_round_trip import initial_pair,two_arm_step,shared_square,complementing_turn,entry_row,append_rows,source_step,marks,prepare
from check_common_edge_finish import compulsory_edge_charts,blocked_split
from collections import Counter
p,_=two_arm_step(initial_pair());s,C,U=shared_square(p,(0,1));g,_=complementing_turn(s,C,U);r,_=entry_row(g,set(range(5)),set(range(8)),(4,4));g=append_rows(g,[r]);g=source_step(g,earlier=set(range(8)));m,row,free=prepare(g);p=18;a,b=sorted(m.witness);N=g[p];H=set(range(19))-N-{p};print('path',sorted(N),'edges',[(i,j) for i,j in combinations(sorted(N),2) if j in g[i]],'mark',m,'free',sorted(free));print('tag edge common',sorted(g[a]&g[b]),'common miss on path',sorted(N-g[a]-g[b]),'pivot compulsory',bool(blocked_split(g,H)),'chart before',compulsory_edge_charts(g,p))
from check_parent_miss_capacity import solve_n
counts=Counter();success=[];reach=[]
for k in range(len(free)+1):
    for F in combinations(sorted(free),k):
        R=(row-free)|set(F)
        try:h=append_rows(g,[R])
        except AssertionError:continue
        cs=compulsory_edge_charts(h,p);target=[t for t in cs if t[1]==19 and {t[2],t[3]}=={a,b}];counts[bool(target)]+=1
        if target:success.append(F)
        solver,_,_=solve_n(h,4)
        with solver:
            if solver.solve():reach.append((F,bool(target)))
        if R==row:print('actual free first',F,'common on edge',sorted(N&R),'tag contacts in new row',sorted(R&m.witness),'charts',cs)
print('legal rows by same chart',counts,'successful free subsets',success,'reach 24',reach)
