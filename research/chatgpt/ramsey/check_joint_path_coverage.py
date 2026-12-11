"""Exact joint coverage of two vertex-disjoint induced red paths (>=2 vertices).
Cross-path links unrestricted. Same candidates and tie break as greedy test.
"""
from itertools import combinations
from check_segment_coverage import candidates,segments,parent,independence

def optimal(g):
    n=len(g);full=(1<<n)-1;groups=[[] for _ in range(n+1)]
    def visit(first,last,mask,av):
        if last>first:groups[mask.bit_count()].append(mask)
        adj=g[last];s=adj&av
        while s:
            b=s&-s;s^=b;visit(first,b.bit_length()-1,mask|b,av&~adj&~b)
    for i in range(n):visit(i,i,1<<i,full^(1<<i))
    sizes=[i for i in range(n,1,-1) if groups[i]]
    best=(0,0)
    if sizes:best=(groups[sizes[0]][0],0)
    for i,j in sorted(((i,j) for i in sizes for j in sizes if j<=i and i+j<=n),key=lambda p:-sum(p)):
        if i+j<=best[0].bit_count():break
        for a in groups[i]:
            for b in groups[j]:
                if not a&b:return a,b
    return best

def verify_path(g,p):
    if not p:return
    degrees=[(r&p).bit_count() for i,r in enumerate(g) if p>>i&1];assert degrees.count(1)==2 and max(degrees)<=2
    seen=p&-p;todo=seen
    while todo:
        bit=todo&-todo;todo^=bit;nb=g[bit.bit_length()-1]&p&~seen;seen|=nb;todo|=nb
    assert seen==p

def run():
    g=parent()
    for k in range(6,10):
        summary={};best=None;count=0
        for name,h in candidates(g,k):
            count+=1;a,b=optimal(h);assert not(a&b);verify_path(h,a);verify_path(h,b)
            lens=(a.bit_count(),b.bit_count());n=len(h);score=(sum(lens),n)
            old=sum(segments(h,2,name=='ring'));assert old<=score[0]
            prev=summary.get(n,(0,0));summary[n]=(max(old,prev[0]),max(score[0],prev[1]))
            if best is None or score>best[0]:best=score,h,lens
        if not best:break
        (cover,n),g,lens=best;blue=independence(g)((1<<n)-1);assert blue<k and all(not(g[i]&g[j]) for i,j in combinations(range(n),2) if g[i]>>j&1)
        print(k,count,'order:(greedy,joint)',sorted(summary.items()),'selected',n,lens,'blue',blue,flush=True)
if __name__=='__main__':run()
