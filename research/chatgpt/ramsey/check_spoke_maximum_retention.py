"""Combine exhaustive deletion tests, keeping the spoke (0..12) intact.
Recompute cases with 0 or 1 omissions among 13..15. Read exhaustive counts
for 2 or 3 omissions; they include all tail subsets, not just maximal ones."""
from check_batch_a_capacity import hosts,Path,sys,subprocess
from check_cross_route_return import initial_pair,two_arm_step,run
from collections import Counter,defaultdict
from itertools import combinations
here=Path(__file__).resolve().parent;path=here.parents[1]/'grothendieck'/'r55_42some.g6';G=list(hosts(path));p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));B={13,14,15};ans={}
for file in ('spoke_prefix_pair_release.txt','spoke_prefix_triple_release.txt'):
    for line in (here/file).read_text().splitlines():
        o,t,n=map(int,line.split());omit={8+i for i in range(8) if o>>i&1}
        if omit<=B:ans[tuple(sorted((B-omit)|{16+i for i in range(8) if t>>i&1}))]=n
for omit in (set(),{13},{14},{15}):
    J=B-omit;P=sorted(set(range(13))|J);mask=lambda u:sum(1<<i for i,v in enumerate(P) if v!=u and m[tuple(sorted((u,v)))]);ds=defaultdict(list)
    for i in range(16,24):ds[mask(i)].append(i)
    out=subprocess.run([sys.argv[1],str(path)],input=' '.join(str(mask(u)) for u in P),text=True,capture_output=True,check=True);matches=defaultdict(set)
    for line in out.stdout.splitlines():
        ix,*mp=map(int,line.split());g=G[ix];pairs=[]
        for w in set(range(42))-set(mp):pairs.extend((i,w) for i in ds[sum((g[w]>>v&1)<<k for k,v in enumerate(mp))]);
        def visit(f,j):
            matches[tuple(sorted(J|set(f)))].add(ix)
            for k in range(j,len(pairs)):
                i,w=pairs[k]
                if i not in f and w not in f.values() and all(bool(g[w]>>v&1)==m[tuple(sorted((i,u)))] for u,v in f.items()):visit({**f,i:w},k+1)
        visit({},0)
    ans.update({s:len(ids) for s,ids in matches.items()})
print('subsets by size',Counter(map(len,ans)));print('largest',[(s,n) for s,n in sorted(ans.items()) if len(s)==max(map(len,ans))]);assert all(t in ans for s in ans for t in combinations(s,max(0,len(s)-1)))
