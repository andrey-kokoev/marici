"""Gain facets from conditional maximum sets. No pair-union table. Old graph only.
Group incoming supports and conditional witnesses before building their facets.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from ramsey_gain_antichain import independent,extend,facets,family


def audit(g,example=()):
    n=len(g);full=(1<<n)-1;I=independent(g);r=1<<n
    bins={}
    for i,row in enumerate(g):bins.setdefault(row.bit_count(),[]).append(i)
    groups=list(bins.values());P=[]
    for w in product(*(permutations(V) for V in groups)):
        p=list(range(n))
        for V,W in zip(groups,w):
            for i,k in zip(V,W):p[i]=k
        if all(((g[i]>>j)&1)==((g[p[i]]>>p[j])&1) for i in range(n) for j in range(i)):P.append(tuple(p))
    @lru_cache(None)
    def move(x,p):return sum(1<<p[i] for i in range(n) if x>>i&1)|(x&r)
    # Maximal independent sets on the named induced domain, via pivoted clique search in the complement.
    N=[full&~(g[i]|(1<<i)) for i in range(n)]
    @lru_cache(None)
    def maximal(D):
        def visit(m,C,B):
            if not(C|B):yield m;return
            piv=max((i for i in range(n) if (C|B)>>i&1),key=lambda i:(C&N[i]).bit_count());opts=C&~N[piv]
            while opts:
                v=opts&-opts;i=v.bit_length()-1;yield from visit(m|v,C&N[i],B&N[i]);opts^=v;C^=v;B|=v
        return tuple(visit(0,D,0))
    @lru_cache(None)
    def maxima(D):
        L=maximal(D);k=max(x.bit_count() for x in L);return k,tuple(x for x in L if x.bit_count()==k)
    a,M=maxima(full);F=facets(t for x in M for t in maximal(full^x));stats=Counter();types=Counter()
    for S in I:
        if min(move(S,p) for p in P)!=S:continue
        H=[p for p in P if move(S,p)==S];b,W=maxima(full^S);c=max(a,1+b);old=F if c==a else ();base=set(old)|{(f&~S)|r for f in old};cond=set();seen=set();nr=0
        if b==c-1:
            for x in W:
                if x in seen:continue
                imgs={move(x,p) for p in H};seen.update(imgs);nr+=1
                # One transporter per image suffices since the entire facet family is moved.
                todo=set(imgs)
                for p in H:
                    y=move(x,p)
                    if y in todo:todo.remove(y);cond.update(move(t,p) for t in maximal(full^x))
        out=facets(base|cond);only=set(out)-set(facets(base));typ='gain' if c>a else 'stay-active' if seen else 'stay-no-new-max';types[typ]+=1
        if any(move(S,p) in example for p in P):print('example',S,'alpha residual',b,'conditional max sets/orbits',len(seen),nr,'new facets',len(only),'total',len(out))
        images=set()
        for p in P:
            s=move(S,p)
            if s in images:continue
            images.add(s);child=extend(g,s);K=independent(child);assert c==max(t.bit_count() for t in K) and tuple(sorted(move(t,p) for t in out))==family(K,K,c)
        stats.update(reps=1,supports=len(images),conditional_max=len(seen),conditional_orbits=nr,redundant_active=int(bool(seen) and not only))
    print('group',len(P),dict(types),dict(stats),flush=True)

if __name__=='__main__':
    for n,cycle in [(7,True),(8,False),(8,True)]:
        g=tuple(sum(1<<j for j in range(n) if abs(i-j)==1 or cycle and abs(i-j)==n-1) for i in range(n));audit(g)
    g=tuple(sum(1<<j for j in range(8) if abs(i-j)==1) for i in range(8));audit(extend(extend(g,5),2),(33,36))
