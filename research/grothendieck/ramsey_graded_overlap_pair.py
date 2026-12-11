"""Two ordered additions to an arbitrary triangle-free parent. Cumulative grade
bounds via signed unions of failed hit tests. No support-pair enumeration in predict().
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations,product


def predict(g,perms=()):
    n=len(g);full=(1<<n)-1;perms=perms or [tuple(range(n))]
    assert all(sorted(p)==list(range(n)) and all((g[i]>>j&1)==(g[p[i]]>>p[j]&1) for i,j in combinations(range(n),2)) for p in perms)
    maps=[[sum(1<<p[i] for i in range(n) if m>>i&1) for m in range(full+1)] for p in perms]
    @lru_cache(None)
    def key(u,v):return min((min(f[u],f[v]),max(f[u],f[v])) for f in maps)
    def sets(k):
        return [sum(1<<i for i in X) for X in combinations(range(n),k) if all(not(g[i]>>j&1) for i,j in combinations(X,2))]
    a=next(k for k in range(n,-1,-1) if sets(k)); layers={k:sets(k) for k in range(max(0,a-1),min(n,a+2)+1)}
    @lru_cache(None)
    def free(u,v,pos):
        if not u and not v:return 1
        if not u:return free(v,0,pos)
        b=u&-u;i=b.bit_length()-1
        return free(u^b,v,pos)+free(u&~(b|g[i]),v&~b if pos else v,pos)
    costs={};distinct={False:set(),True:set()};raw={False:set(),True:set()}
    @lru_cache(None)
    def F(b,c,pos):
        if min(b,c)<a:return 0
        s=layers.get(min(b,c),[]);t=layers.get(c,[]);both=[] if pos else layers.get(c-1,[])
        # If S must hit a subset of X then S union T automatically hits X.
        both=[x for x in both if not any((x&y)==y for y in s+t)]
        coef={(0,0):1}
        for h,k in [(x,0) for x in s]+[(0,x) for x in t]+[(x,x) for x in both]:
            for (u,v),w in list(coef.items()):
                idx=(u|h,v|k);coef[idx]=coef.get(idx,0)-w
            coef={z:w for z,w in coef.items() if w}
        raw[pos].update(coef);orb=Counter()
        for (u,v),w in coef.items():orb[key(u,v)]+=w
        coef={t:w for t,w in orb.items() if w};costs[b,c,pos]=len(coef);distinct[pos].update(coef)
        return sum(w*free(full^u,full^v,pos) for (u,v),w in coef.items())
    res={}
    for pos in [False,True]:
        for i,j in product(range(2),repeat=2):
            b=a+i;c=b+j
            res[pos,i,j]=F(b,c,pos)-F(b-1,c,pos)-F(b,c-1,pos)+F(b-1,c-1,pos)
    terms={p:(len(raw[p]),len(distinct[p])) for p in distinct}
    return res,terms,free(full,full,False),free(full,full,True)


def replay(g):
    # Direct named rows and maximum independent sets of each child, not signed unions.
    n=len(g);I=[0]
    for i,v in enumerate(g):I += [s|(1<<i) for s in I if not s&v]
    a=max(s.bit_count() for s in I);out=Counter()
    for s in I:
        H=I+[x|(1<<n) for x in I if not x&s];b=max(x.bit_count() for x in H);M=[x for x in H if x.bit_count()==b]
        for t in H:out[bool(t>>n),b-a,int(any(not x&t for x in M))]+=1
    return out

if __name__=='__main__':
    for n,cycle in [(5,True),(6,False),(7,True),(8,False),(8,True)]:
        edges=[(i,i+1) for i in range(n-1)]+([(0,n-1)] if cycle else []);g=tuple(sum(1<<(i^j^v) for i,j in edges if v in (i,j)) for v in range(n));assert len(set(g))==n
        perms=[tuple((k+sign*i)%n for i in range(n)) for k in range(n) for sign in (1,-1)] if cycle else [tuple(range(n)),tuple(reversed(range(n)))]
        r,stats,neg,pos=predict(g,perms);assert Counter(r)==replay(g)
        print(('C' if cycle else 'P')+str(n),'paths',list(r.values()),'terms before/after grouping',stats,'named pairs',neg,pos,flush=True)
