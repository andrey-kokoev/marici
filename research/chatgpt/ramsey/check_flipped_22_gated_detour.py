"""Incremental exact detour SAT. Share the mixed-clique clauses across cuts.
argv: embedding binary, deleted count, embedding index, [start], [count]."""
from check_six_spoke_row_origins import h
from check_batch_a_capacity import hosts,Path,sys,subprocess,combinations
from check_turn_above_40 import Solver,bad_cliques
from itertools import chain
P=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6';G=list(hosts(P));d,emb=map(int,sys.argv[2:4]);start=int(sys.argv[4]) if len(sys.argv)>4 else 0;num=int(sys.argv[5]) if len(sys.argv)>5 else None
text=' '.join(str(sum(1<<v for v in s)) for s in h);lines=subprocess.run([sys.argv[1],str(P)],input=text,text=True,capture_output=True,check=True).stdout.splitlines();assert len(lines)==4
ix,*mp=map(int,lines[emb].split());g=G[ix].copy();a,b=mp[2],mp[21];C=set(mp);V=set(range(42));O=sorted(V-C);g[a]|=1<<b;g[b]|=1<<a;old=[{v for v in V if w>>v&1} for w in g];obs=[set(q)-C for q in bad_cliques(old,5)];cuts=[s for s in combinations(O,d) if all(not t.isdisjoint(s) for t in obs)];print('host',ix,'embedding',emb,'legal bases',len(cuts),flush=True)
# Optional differential-only mode skips bases identical to host 0. Their
# results transfer only AFTER the whole relevant host-0 scan is certified.
if len(sys.argv)>6 and sys.argv[6]=='diff':
    from check_star_detour_equivalences import normalize
    orders,delta=normalize(lines,G);ends={orders[emb][v] for v in delta};assert emb in (2,3);cuts=[s for s in cuts if ends.isdisjoint(s)];print('distinct from host 0:',len(cuts),'edge',sorted(ends),flush=True)
# var i+1 is positive when old vertex i is deleted. All new links free.
new=range(42,42+d-1);pairs=list(combinations(range(42+d-1),2));edge={e:n for n,e in enumerate((e for e in pairs if e[1]>=42),43)};cs=[]
for k in range(1,min(5,d-1)+1):
    for q in combinations(range(42),5-k):
        for color in (False,True):
            if not all((v in old[u])==color for u,v in combinations(q,2)):continue
            for t in combinations(new,k):cs.append([v+1 for v in q if v not in C]+[edge[e]*(-1 if color else 1) for e in combinations(q+t,2) if e[1]>=42])
# New vertices are unlabeled. Order their contact words on the fixed core.
# A prefix indicator means all earlier bits matched; ties need no tie-break.
aux=max(edge.values());
for x,y in zip(new,new[1:]):
    prev=None
    for v in mp:
        a1,b1=edge[v,x],edge[v,y];guard=[] if prev is None else [-prev]
        cs.append(guard+[-a1,b1]);aux+=1
        cs.extend([guard+[a1,b1,aux],guard+[-a1,-b1,aux]])
        prev=aux
with Solver(name='cadical195',bootstrap_with=cs) as s:
    batch=cuts[start:start+num if num is not None else None];done=0
    for cut in batch:
        if s.solve(assumptions=[(i+1)*(1 if i in cut else -1) for i in O]):
            z=set(s.get_model());W=sorted(V-set(cut))+list(new);H=[{j for j,v in enumerate(W) if u!=v and ((v in old[u]) if max(u,v)<42 else edge[tuple(sorted((u,v)))] in z)} for u in W];assert len(H)==41 and next(bad_cliques(H,5),None) is None
            print('WITNESS host',ix,'cut',cut,'rows (host labels)',[sorted(W[i] for i in r) for r in H[-(d-1):]],flush=True);break
        done+=1
    print('excluded',done,'in interval starting',start,'of',len(cuts),flush=True)
