"""Local inverse test: do old second-color pentagon charts extend to a
first-color neighborhood with the old anchors as the doubled position?"""
from itertools import combinations
from check_cross_route_return import initial_pair,two_arm_step,run
from check_pivot_preparation import pentagon_bags,blue_pair_templates
p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));V=set(range(16));g=[{j for j in V if i!=j and m[tuple(sorted((i,j)))]} for i in range(16)];charts=blue_pair_templates(g)
quads=[set(q) for q in combinations(sorted(V),4) if all(j not in g[i] for i,j in combinations(q,2))];legal=[];matches=[]
for q in combinations(sorted(V),6):
    R=set(q);bags=pentagon_bags(g,R)
    if sorted(map(len,bags))!=[1,1,1,1,2] or any(not R&t for t in quads):continue
    assert not any(all(j in g[i] for i,j in combinations(t,2)) for t in combinations(q,3));legal.append(q)
    pair,= [s for s in bags if len(s)==2];ch=charts.get(tuple(sorted(pair)))
    if ch and ch[1]<=R:matches.append((q,sorted(pair),sorted(ch[1])))
print('legal doubled pentagon neighborhoods',len(legal),'meeting 15',[q for q in legal if 15 in q]);print('reciprocal charts',matches)
