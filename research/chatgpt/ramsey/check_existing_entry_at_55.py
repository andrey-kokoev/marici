"""Direct trial of the existing entry rule on the two 24s. Keep the
original seed and square roles; do not substitute a repair or fallback."""
from itertools import combinations
from check_cross_route_return import initial_pair,two_arm_step,run
from check_flag_square_entry import entry_row
p,_=two_arm_step(initial_pair());S=set(range(5));T=set(range(5,8));A=S|T
for via in ((3,5),(4,4)):
    _,m,_=run(p,(0,1),via);V=set(range(24));g=[{j for j in V if j!=i and m[tuple(sorted((i,j)))]} for i in range(24)]
    try:row,_=entry_row(g,S,A,(4,5),(5,5))
    except ValueError as e:print(via,str(e));assert str(e)=='square contacts leave an obligation uncovered'
    else:raise AssertionError(('unexpected row',row))
    sq={v for v in V-A if len(g[v]&T)==1 for t in g[v]&T if any(b in g[a] for a in (g[v]&S)-g[t] for b in (g[t]&S)-g[v])}
    needs=[q for q in combinations(sorted(V-A),4) if all(not m[e] for e in combinations(q,2))];miss=[q for q in needs if sq.isdisjoint(q)]
    print('square contacts',sorted(sq),'uncovered/remaining',len(miss),len(needs),'first witness',miss[0])
