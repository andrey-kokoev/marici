"""Distinguish the degree required by the recorded target from a degree
required only by order-22 extensions in the known 42s."""
from check_fill_neighborhood14 import m,V,out,mask
from check_batch_a_capacity import hosts,Path,subprocess,sys,combinations
from collections import defaultdict,Counter
path=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6';G=list(hosts(path));base=[mask(j for j in V if i!=j and m[tuple(sorted((i,j)))]) for i in sorted(V)];res=subprocess.run([sys.argv[1],str(path)],input=' '.join(map(str,base)),text=True,capture_output=True,check=True);maps=res.stdout.splitlines();assert len(maps)==274;orders=defaultdict(set);fits=defaultdict(set);caps=Counter();degrees=[]
for line in maps:
    ix,*mp=map(int,line.split());g=G[ix];p=mp[14];maxdegree=[11];
    def add(v,S):return not any(g[i]>>j&g[i]>>k&g[j]>>k&1 for i,j,k in combinations([w for w in S if g[v]>>w&1],3))
    def visit(extra,cand):
        nb=[v for v in extra if g[p]>>v&1];d=11+len(nb);orders[16+len(extra)].add(d);maxdegree[0]=max(d,maxdegree[0]);assert d<=13
        if len(nb)==2:
            a,b=sorted(mask(i for i,w in enumerate(mp) if g[v]>>w&1) for v in nb);key=(a,b,bool(g[nb[0]]>>nb[1]&1));assert key in out;fits[key].add(ix);caps[key]=max(caps[key],16+len(extra))
        for i,v in enumerate(cand):
            if add(v,mp+extra):visit(extra+[v],cand[i+1:])
    visit([],sorted(v for v in set(range(42))-set(mp) if add(v,mp)));degrees.append(maxdegree[0])
print('catalogue degrees by order',sorted((n,sorted(ds)) for n,ds in orders.items()));print('max degree by embedding',Counter(degrees));print('lifts fitting (pair,hosts,max order)',[(k,len(hs),caps[k]) for k,hs in fits.items()]);print('recorded degrees',[(n,sum(m[tuple(sorted((i,14)))] for i in range(n) if i!=14)) for n in range(16,25)])
