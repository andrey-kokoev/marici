"""Read an unlabelled cyclic coordinate by an intrinsic red two-step rule. No automorphism-group routine."""
from itertools import combinations
adj=[set() for _ in range(13)]
def edge(i,j):adj[i].add(j);adj[j].add(i)
for i,j in [(0,1),(1,2),(2,3),(3,4),(4,0),(0,6),(1,7),(4,7),(5,6),(5,7)]:edge(i,j)
for i,S in enumerate(((0,2,5),(1,3,5),(2,4,6),(3,6,7)),8):
 edge(i,12)
 for j in S:edge(i,j)
def advance(u,v):
 candidates=[w for w in adj[v]-{u} if adj[u]&adj[w]=={v}];assert len(candidates)==1;return v,candidates[0]
darts={(u,v) for u in range(13) for v in adj[u]};cycles=[]
while darts:
 start=min(darts);d=start;path=[]
 while d in darts:path.append(d[0]);darts.remove(d);d=advance(*d)
 assert d==start and len(set(path))==len(path)==13
 shift=dict(zip(path,path[1:]+path[:1]));assert all((j in adj[i])==(shift[j] in adj[shift[i]]) for i,j in combinations(path,2))
 steps=sorted(k for k in range(1,13) if path[k] in adj[path[0]]);cycles.append(path);print(path,steps)
print('root opposite pairs',[(u,w) for u,w in combinations(sorted(adj[12]),2) if adj[u]&adj[w]=={12}])
