"""Delete each old role in turn; test all subsets of the original eight tail
roles with all links preserved. Argv: catalog_marked_embeddings binary."""
from check_batch_a_capacity import hosts,Path,sys,subprocess
from check_cross_route_return import initial_pair,two_arm_step,run
from collections import defaultdict
p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));path=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6';G=list(hosts(path))
for omit in range(16):
    P=[i for i in range(16) if i!=omit];mask=lambda v:sum(1<<i for i,w in enumerate(P) if v!=w and m[tuple(sorted((v,w)))]);want=defaultdict(list)
    for v in range(16,24):want[mask(v)].append(v)
    res=subprocess.run([sys.argv[1],str(path)],input=' '.join(str(mask(v)) for v in P),text=True,capture_output=True,check=True);fits=defaultdict(set)
    for l in res.stdout.splitlines():
        ix,*mp=map(int,l.split());g=G[ix];ds=[];occ=set(mp)
        for v in range(42):
            if v in occ:continue
            r=sum((g[v]>>w&1)<<i for i,w in enumerate(mp));ds.extend((u,v) for u in want.get(r,()))
        def choose(f,start):
            fits[tuple(sorted(f))].add(ix)
            for j in range(start,len(ds)):
                u,v=ds[j]
                if u not in f and v not in f.values() and all(bool(g[v]>>b&1)==m[tuple(sorted((u,a)))] for a,b in f.items()):choose({**f,u:v},j+1)
        choose({},0)
    mx=max(map(len,fits));print('omit',omit,'individual',sorted(s[0] for s in fits if len(s)==1),'max',mx,'best',[(s,len(fits[s])) for s in sorted(fits) if len(s)==mx],flush=True)
