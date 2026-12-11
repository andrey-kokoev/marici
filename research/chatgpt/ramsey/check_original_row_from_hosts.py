"""Nearest replacements to the original row, read from the [5,5] hosts.
Do not require [4,5] or preserve the links to the other batch vertices."""
from check_batch_a_capacity import hosts,Path,sys,subprocess,combinations
from check_cross_route_return import run,initial_pair,two_arm_step
from collections import defaultdict
p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));V=range(16);mask=lambda s:sum(1<<v for v in s);base=[mask(j for j in V if i!=j and m[tuple(sorted((i,j)))]) for i in V];T=mask(i for i in V if m[i,16]);path=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6';G=list(hosts(path));s=subprocess.run([sys.argv[1],str(path)],input=' '.join(map(str,base)),text=True,capture_output=True,check=True);rows=defaultdict(set);maps=s.stdout.splitlines();assert len(maps)==274
for l in maps:
    ix,*mp=map(int,l.split());g=G[ix];
    for v in set(range(42))-set(mp):rows[mask(i for i,w in enumerate(mp) if g[v]>>w&1)].add(ix)
tri=[mask(q) for q in combinations(V,3) if all(m[e] for e in combinations(q,2))];legal={r for r in rows if all(r&t!=t for t in tri)}
for name,L in [('all',set(rows)),('[4,5]',legal)]:
    d=min((r^T).bit_count() for r in L);best=sorted(r for r in L if (r^T).bit_count()==d);print(name,'rows',len(L),'distance',d,'nearest',[( [i for i in V if (r^T)>>i&1],len(rows[r])) for r in best]);print('invariant links',[(i,bool(T>>i&1)) for i in V if all((r^T)>>i&1 for r in L)])
