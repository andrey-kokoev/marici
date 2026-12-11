"""Read ordered next pairs from catalogue extensions of the original 16.
Score against both recorded rows, then audit the existing internal writer."""
from check_batch_a_capacity import hosts,Path,sys,subprocess,combinations
from check_cross_route_return import run,initial_pair,two_arm_step
from ramsey_batch_links import wire_footprints
from itertools import permutations
from collections import Counter
p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));V=set(range(16));base=[{j for j in V if i!=j and m[tuple(sorted((i,j)))]} for i in range(16)];T=[{i for i in V if m[i,j]} for j in (16,17)];mut=m[16,17];mask=lambda s:sum(1<<i for i in s);path=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6';G=list(hosts(path));res=subprocess.run([sys.argv[1],str(path)],input=' '.join(str(mask(r)) for r in base),text=True,capture_output=True,check=True);best={}
for line in res.stdout.splitlines():
    ix,*mp=map(int,line.split());g=G[ix]
    def add(v,S):return not any(g[i]>>j&g[i]>>k&g[j]>>k&1 for i,j,k in combinations([w for w in S if g[v]>>w&1],3))
    cand=sorted(v for v in set(range(42))-set(mp) if add(v,mp));row={v:mask(i for i,w in enumerate(mp) if g[v]>>w&1) for v in cand}
    def walk(extra,rem):
        for u,v in permutations(extra,2):
            key=(row[u],row[v],bool(g[u]>>v&1));best[key]=max(best.get(key,0),16+len(extra))
        for i,v in enumerate(rem):
            if add(v,mp+extra):walk(extra+[v],rem[i+1:])
    walk([],cand)
for n in (18,21,22):
    opts={k for k,z in best.items() if z>=n};distance=lambda k:(k[0]^mask(T[0])).bit_count()+(k[1]^mask(T[1])).bit_count()+(k[2]!=mut);d=min(map(distance,opts));closest=[k for k in sorted(opts) if distance(k)==d];print('order',n,'pairs',len(opts),'distance',d,'ties',len(closest))
    for a,b,c in closest:
        rows=[{i for i in V if r>>i&1} for r in (a,b)];h,tr=wire_footprints(base,rows,(4,5));print('flip old contacts',*[sorted(s^t) for s,t in zip(rows,T)],'mutual',c,'writer',16 in h[17],'trace',tr)
