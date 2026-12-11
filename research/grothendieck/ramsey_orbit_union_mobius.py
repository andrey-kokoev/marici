"""Orbit-first inclusion-exclusion: build the join poset of failure masks up to
symmetry, then invert its containment counts. No history of used tests is required.
"""
from collections import Counter,deque
from functools import lru_cache
from itertools import combinations,product


def kernel(g,perms,emit=None):
    packets={}
    n=len(g);full=(1<<n)-1
    maps=[[sum(1<<p[i] for i in range(n) if m>>i&1) for m in range(full+1)] for p in perms]
    layers={k:[sum(1<<i for i in X) for X in combinations(range(n),k) if all(not(g[i]>>j&1) for i,j in combinations(X,2))] for k in range(n+1)}
    a=max(k for k,L in layers.items() if L);stats={p:Counter() for p in [0,1]};unionkeys={p:set() for p in [0,1]}
    @lru_cache(None)
    def free(u,v,p):
        if not u:return free(v,0,p) if v else 1
        bit=u&-u;return free(u^bit,v,p)+free(u&~(bit|g[bit.bit_length()-1]),v&~bit if p else v,p)
    @lru_cache(None)
    def invert(tests,p):
        test_id=tests;tests=set(tests);sw=all((v,u) in tests for u,v in tests)
        G=[(f,k) for f in maps for k in range(1+int(sw))]
        def image(x,t):
            u,v=x;f,k=t;return (f[v],f[u]) if k else (f[u],f[v])
        def rep(x):return min(image(x,t) for t in G)
        todo=deque([(0,0)]);seen={(0,0)};ops=0
        while todo:
            x=todo.popleft();H=[t for t in G if image(x,t)==x];pending=set(tests)
            while pending:
                y=min(pending);pending.difference_update(image(y,t) for t in H)
                z=(x[0]|y[0],x[1]|y[1]);ops+=1
                if z==x:continue
                z=rep(z)
                if z not in seen:todo.append(z);seen.add(z)
        # mu is per named element. Multiply by orbit size ONLY for final evaluation.
        lower=[];total=0;inc=0
        for u,v in sorted(seen,key=lambda x:(sum(a.bit_count() for a in x),x)):
            m=int((u,v)==(0,0))
            for y,s,mu in lower:
                if y[0].bit_count()+y[1].bit_count()>=u.bit_count()+v.bit_count():continue
                count=0
                for t in G:
                    x,z=image(y,t);count+=int(x&u==x and z&v==z)
                inc+=len(G);assert count%s==0;m-=mu*(count//s)
            if m:
                s=sum(image((u,v),t)==(u,v) for t in G);lower.append(((u,v),s,m));total+=m*(len(G)//s)*free(full^u,full^v,p)
                unionkeys[p].add(min((min(f[u],f[v]),max(f[u],f[v])) for f in maps))
        st=stats[p];st['peak_classes']=max(st['peak_classes'],len(seen));st['join_placements']+=ops;st['incidence_image_tests']+=inc;st['distinct_inversions']+=1
        if emit is not None:packets[test_id,p]=(sw,tuple((y,mu) for y,_,mu in lower))
        return total
    @lru_cache(None)
    def F(b,c,p):
        if min(b,c)<a:return 0
        s=layers.get(min(b,c),[]);t=layers.get(c,[]);z=[] if p else [x for x in layers.get(c-1,[]) if not any(x&y==y for y in s+t)]
        tests=tuple(sorted([(x,0) for x in s]+[(0,x) for x in t]+[(x,x) for x in z]));total=invert(tests,p)
        if emit is not None:emit(b,c,p,packets[tests,p])
        return total
    res={}
    for p,i,j in product(range(2),repeat=3):
        b=a+i;c=b+j;res[p,i,j]=F(b,c,p)-F(b-1,c,p)-F(b,c-1,p)+F(b-1,c-1,p)
    return res,[(dict(stats[p]),len(unionkeys[p])) for p in range(2)]


if __name__=='__main__':
    from ramsey_graded_overlap_pair import replay
    for n,cycle in [(7,True),(8,False)]:
        E=[(i,i+1) for i in range(n-1)]+([(0,n-1)] if cycle else []);g=tuple(sum(1<<(i^j^v) for i,j in E if v in (i,j)) for v in range(n));P=[tuple((k+h*i)%n for i in range(n)) for k in range(n) for h in (-1,1)] if cycle else [tuple(range(n)),tuple(reversed(range(n)))]
        r,s=kernel(g,P);assert Counter(r)==replay(g);print(('C' if cycle else 'P')+str(n),list(r.values()),s,flush=True)
