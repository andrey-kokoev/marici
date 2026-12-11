"""Reverse test: retain vertices 0..15, delete 16, and keep original links
among all remaining vertices. Which subsets of the later writes still fit?"""
from check_batch_a_capacity import hosts,Path,sys,subprocess
from check_cross_route_return import initial_pair,two_arm_step,run
from itertools import combinations
from collections import defaultdict
p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));path=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6';G=list(hosts(path));old=range(16);tail=range(17,24);mask=lambda v:sum(1<<i for i in old if i!=v and m[tuple(sorted((i,v)))])
res=subprocess.run([sys.argv[1],str(path)],input=' '.join(str(mask(v)) for v in old),text=True,capture_output=True,check=True);maps=res.stdout.splitlines();assert len(maps)==274;fits=defaultdict(set);dist={v:16 for v in range(16,24)};joint=128
for line in maps:
    host,*mp=map(int,line.split());g=G[host];byrow=defaultdict(list)
    for v in set(range(42))-set(mp):byrow[sum((g[v]>>w&1)<<i for i,w in enumerate(mp))].append(v)
    # Minimum number of prefix-to-tail flips. Assign eight distinct host vertices;
    # do not count links inside the tail. dp is indexed by assigned route roles.
    dp=[0]+[129]*255
    for row,vs in byrow.items():
        costs=[(row^mask(v)).bit_count() for v in range(16,24)]
        for j,c in enumerate(costs):dist[16+j]=min(dist[16+j],c)
        for _ in vs:
            for s in range(254,-1,-1):
                if dp[s]>=joint:continue
                free=255^s
                while free:
                    bit=free&-free;free-=bit;t=s|bit;dp[t]=min(dp[t],dp[s]+costs[bit.bit_length()-1])
    joint=min(joint,dp[255])
    def visit(v,f):
        if v==24:fits[tuple(f)].add(host);return
        visit(v+1,f)
        for w in byrow[mask(v)]:
            if w not in f.values() and all(bool(g[w]>>b&1)==m[a,v] for a,b in f.items()):visit(v+1,{**f,v:w})
    visit(17,{})
print('separate minima',dist,'joint cross-link minimum',joint);print('hosts for each later row alone',[(v,len(fits.get((v,),()))) for v in tail]);print('maximal fitting subsets',[(s,len(h)) for s,h in fits.items() if not any(set(s)<set(t) for t in fits)])
