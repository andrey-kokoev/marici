"""How much of the same 42 can we keep after reversing 2--21? Keep the
embedded 22 and all other marks; delete outside vertices only."""
from check_six_spoke_row_origins import h
from check_batch_a_capacity import hosts,Path,subprocess,sys,combinations
from collections import Counter
from itertools import chain
P=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6';G=list(hosts(P));args=' '.join(str(sum(1<<v for v in r)) for r in h);res=subprocess.run([sys.argv[1],str(P)],input=args,text=True,capture_output=True,check=True);seen=0
for line in res.stdout.splitlines():
 ix,*mp=map(int,line.split());seen+=1;g=G[ix];a,b=mp[2],mp[21];assert not g[a]>>b&1;core=set(mp);cm={v for v in range(42) if (g[a]&g[b])>>v&1};tri=[set(q) for q in combinations(sorted(cm),3) if all(g[u]>>v&1 for u,v in combinations(q,2))];obs=[t-core for t in tri];assert all(obs);outside=sorted(set(chain.from_iterable(obs)))
 for d in range(len(outside)+1):
    cuts=[s for s in combinations(outside,d) if all(not t.isdisjoint(s) for t in obs)]
    if cuts:break
 earliest=min(map(len,obs));print(ix,'pair',a,b,'common',len(cm),'triangles by outside count',dict(Counter(map(len,obs))),'first bad order',22+earliest,'largest legal',42-d,'minimum cuts',cuts)
 # Directly verify a maximal witness, including second-class cliques.
 g=g.copy();g[a]|=1<<b;g[b]|=1<<a;W=set(range(42))-set(cuts[0]);
 for c in [True,False]:assert not any(all(bool(g[u]>>v&1)==c for u,v in combinations(q,2)) for q in combinations(W,5))
assert seen==4
