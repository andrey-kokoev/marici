"""Parallel transport a transverse arrow round a straight red walk by actual red squares."""
from r35_straight_walk import adj,advance
from itertools import permutations
frames=0;slopes=set()
for o in range(13):
 for a,b in permutations(adj[o],2):
    if advance(a,o)[1]==b:continue
    x=[o,a];y=[b]
    while len(x)<14:x.append(advance(*x[-2:])[1])
    for u,v in zip(x,x[1:]):
        opp=(adj[v]&adj[y[-1]])-{u};assert len(opp)==1;y.append(opp.pop())
    assert x[-1]==o and y[-1]==b
    p=dict(zip(x[:-1],x[1:]));q=dict(zip(x[:-1],y[:-1]));assert all(p[q[v]]==q[p[v]] for v in p);k=x.index(b);assert all(q[v]==x[(i+k)%13] for i,v in enumerate(x[:-1]));slopes.add(k);frames+=1
print('ordered transverse frames, offsets',frames,sorted(slopes))
