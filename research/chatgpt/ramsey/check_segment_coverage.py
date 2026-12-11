"""Rank legal outputs by the coverage of a fixed number of disjoint paths.
Greedy longest-first packing, not the global optimum for packing several paths.
Only vertices must be disjoint; red links between different paths are allowed.
"""
from itertools import combinations
from check_path_first_selection import candidates,red_path,parent,independence

def segments(g,m,ring):
    ids=list(range(len(g))); h=g; lens=[]
    for i in range(m):
        p=red_path(h,ring and not i)
        if len(p)<2:break # a singleton is not a path segment here
        assert all(bool(g[ids[v]]>>ids[w]&1)==(a==b+1) for a,v in enumerate(p) for b,w in enumerate(p[:a]))
        lens.append(len(p)); used=set(p);ids=[x for j,x in enumerate(ids) if j not in used]
        h=[sum(1<<j for j,y in enumerate(ids) if g[x]>>y&1) for x in ids]
    return lens

def run(m):
    g=parent()
    for k in range(6,10):
        best=None;by={};count=0
        for name,h in candidates(g,k):
            lens=segments(h,m,name=='ring');score=(sum(lens),len(h));count+=1
            by[len(h)]=max(by.get(len(h),0),sum(lens))
            if best is None or score>best[0]:best=score,h,lens
        if not best:print('stopped',m,k);break
        (cover,n),g,lens=best;alpha=independence(g)((1<<n)-1)
        assert alpha<k and all(not(g[i]&g[j]) for i,j in combinations(range(n),2) if g[i]>>j&1)
        print('budget',m,'k',k,'tested',count,'segments',lens,'selected',n,'largest',max(by),'coverage there',by[max(by)],'blue',alpha,flush=True)
if __name__=='__main__':
    import sys
    for m in map(int,sys.argv[1:] or [2,3]):run(m)
