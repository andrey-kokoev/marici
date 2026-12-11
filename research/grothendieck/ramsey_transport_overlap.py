"""Transport the second missed-set moment over all single-row extensions.
Bit i represents a possible incoming OLD row. No child graph in push().
Future three slots mutually negative; their contacts with incoming root are summed.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations,combinations_with_replacement
from ramsey_gain_antichain import independent,extend


def push(g,b):
    n=len(g);I=independent(g);a=max(x.bit_count() for x in I);full=(1<<len(I))-1
    avoid={x:sum(1<<i for i,s in enumerate(I) if not x&s) for x in range(1<<n)}
    M=[x for x in I if x.bit_count()==a];gain=0
    for x in M:gain|=avoid[x]
    first=gain if b>a else full^gain
    old=[x for x in I if x.bit_count()==b];lift=[x for x in I if x.bit_count()==b-1]
    @lru_cache(None)
    def compatible(u,e,v,f):
        if any(not x&(u|v) for x in old):return 0
        permitted=full
        if not(e or f):
            for x in lift:
                if not x&(u|v):permitted&=~avoid[x]
        return permitted
    @lru_cache(None)
    def weight(union,required,marked):
        start=first&avoid[required]
        if not start:return 0
        slots=[(u,e,(start&avoid[u] if e else start)) for u in I if not u&union for e in range(2-int(marked))];w=0
        for i,j,k in combinations_with_replacement(range(len(slots)),3):
            u,e,x=slots[i];v,f,y=slots[j];t,h,z=slots[k]
            ways=x&y&z&compatible(u,e,v,f)&compatible(u,e,t,h)&compatible(v,f,t,h)
            w+=ways.bit_count()*(1 if i==k else 3 if i==j or j==k else 6)
        return w
    W=[(x,e) for e in [0,1] for x in I if x.bit_count()+e==b-1];out=Counter();coll={};ex=None
    for (x,e),(y,f) in combinations(W,2):
        w=weight(x|y,(x if e else 0)|(y if f else 0),bool(e or f));out[e+f]+=w
        if e or f:continue
        key=(tuple(sorted([weight(x,0,False),weight(y,0,False)])),(x&y).bit_count())
        if key in coll and coll[key][0]!=w and ex is None:ex=key,coll[key],(w,x,y)
        coll[key]=w,x,y
    return out,ex,weight.cache_info().currsize


def verify(g):
    n=len(g);ans=Counter();root=1<<n
    for s in independent(g):
        J=independent(extend(g,s));b=max(x.bit_count() for x in J);M=[x for x in J if x.bit_count()==b];near=[x for x in J if x.bit_count()==b-1];ok=[sum(1<<j for j,t in enumerate(J) if all((u|t)&x for x in M)) for u in J]
        @lru_cache(None)
        def mass(X):
            d=sum(1<<i for i,u in enumerate(J) if not u&X);w=0
            for i,p in enumerate(ok):
                if not d>>i&1:continue
                z=p&d
                while z:
                    bit=z&-z;z-=bit;w+=(d&p&ok[bit.bit_length()-1]).bit_count()
            return w
        for x,y in combinations(near,2):ans[b,int(bool(root&x))+int(bool(root&y))]+=mass(x|y)
        mass.cache_clear()
    return ans

if __name__=='__main__':
    for g in [(48,12,194,194,193,193,60,60),(130,65,176,176,76,76,178,77)]:
        ref=verify(g)
        for b in [4,5]:
            c,ex,sz=push(g,b);assert all(c[i]==ref[b,i] for i in range(3));print('grade',b,[c[i] for i in range(3)],'sum',sum(c.values()),'collision',ex,'union queries incl singles',sz,flush=True)
