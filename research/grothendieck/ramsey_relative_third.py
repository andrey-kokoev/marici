"""Third step on ordered prefix-orbit coefficients. No lifted prefix predicate.
W is a third support modulo the stabilizer of the ordered prefix masks U,V.
The incidence query is evaluated by signed deletion, not by listing support pairs.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from ramsey_orbit_union_mobius import kernel


def run(n,cycle):
    edges=[(i,i+1) for i in range(n-1)]+([(0,n-1)] if cycle else []);g=tuple(sum(1<<(i^j^v) for i,j in edges if v in (i,j)) for v in range(n));full=(1<<n)-1
    P=[tuple((k+d*i)%n for i in range(n)) for k in range(n) for d in (1,-1)] if cycle else [tuple(range(n)),tuple(reversed(range(n)))]
    M=[[sum(1<<p[i] for i in range(n) if x>>i&1) for x in range(full+1)] for p in P]
    I=[x for x in range(full+1) if all(not(x>>i&x>>j&1) for i,j in edges)];a=max(map(int.bit_count,I));cumul={}
    @lru_cache(None)
    def orient(packet):
        sw,ts=packet;res=Counter()
        for (u,v),mu in ts:
            roles=[(u,v),(v,u)] if sw else [(u,v)]
            for pair in {min((f[x],f[y]) for f in M) for x,y in roles}:res[pair]+=mu
        return res
    def emit(b,c,p,packet):cumul[b,c,p]=orient(packet)
    kernel(g,P,emit)
    @lru_cache(None)
    def placements(u,v):
        H=[f for f in M if f[u]==u and f[v]==v];mult=len(P)//len(H);R=[]
        for w in I:
            if w==min(f[w] for f in H):R.append((w,mult*len(H)//sum(f[w]==w for f in H)))
        assert sum(k for _,k in R)==mult*len(I);return R
    @lru_cache(None)
    def free(s,t,p):
        if not s:return free(t,0,p) if t else 1
        b=s&-s;return free(s^b,t,p)+free(s&~(b|g[b.bit_length()-1]),t&~b if p else t,p)
    @lru_cache(None)
    def clauses(w,c,mask):
        out=[]
        for j in range(4):
            if (j==3 and mask&1) or j&(mask>>1):continue
            for x in I:
                if x&w or x.bit_count()!=c-j.bit_count():continue
                out.append((x if j&1 else 0,x if j&2 else 0))
        return tuple(sorted(set(out)))
    @lru_cache(maxsize=150000)
    def hit(s,t,p,cs):
        if not cs:return free(s,t,p)
        x,y=cs[-1];rest=cs[:-1]
        if not ((s&x) or (t&y)):return 0
        return hit(s,t,p,rest)-hit(s&~x,t&~y,p,rest)
    counts={};stats=Counter();unique=set()
    for mask,i,j in product(range(8),range(2),range(2)):
        p=mask&1;b=a+i;c=b+j;weights=Counter()
        for h,k,sgn in [(b,c,1),(b-1,c,-1),(b,c-1,-1),(b-1,c-1,1)]:
            for uv,m in cumul.get((h,k,p),{}).items():weights[uv]+=m*sgn
        stay=total=0
        for (u,v),mu in weights.items():
            if not mu or mask==7:continue
            for w,factor in placements(u,v):
                stats['relative evaluations']+=1;stats['named placement equivalents']+=factor;unique.add((u,v,w))
                s=full&~(u|(w if mask&2 else 0));t=full&~(v|(w if mask&4 else 0))
                ct=free(s,t,p);total+=mu*factor*ct
                cs=clauses(w,c,mask)
                if (0,0) not in cs:stay+=mu*factor*hit(s,t,p,cs)
        counts[mask,f'{i}{j}0']=stay;counts[mask,f'{i}{j}1']=total-stay
    stats['distinct relative triples']=len(unique);hit.cache_clear();return g,counts,stats

if __name__=='__main__':
    from ramsey_graded_twin_kernel import direct
    for n,cycle in [(8,False),(7,True)]:
        g,out,s=run(n,cycle);ref=direct(g);assert all(v==ref[3,m,p] for (m,p),v in out.items());print(n,sum(out.values()),len(out),s,'asymmetric',out[2,'011'],out[4,'011'],flush=True)
