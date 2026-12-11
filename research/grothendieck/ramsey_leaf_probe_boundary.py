"""Named leaf-only continuations expose the old edge relation via grades alone.
Audit the sharp shortest leaf query for K_{m,m} versus one deleted edge.
All supports are distinct old singletons, no positive links between added labels.
"""
from itertools import combinations
from collections import Counter
from math import factorial
from ramsey_gain_antichain import extend,independent


def test(m):
    n=2*m;A=(1<<m)-1;B=A<<m;g=(B,)*m+(A,)*m;h=list(g);h[0]^=1<<m;h[m]^=1;pair=1|1<<m
    ranks=[];flags=[]
    for G in (g,h):
        I=independent(G);al=[];leaf=[]
        for s in range(1<<n):
            al.append(max(x.bit_count() for x in I if x&s==x));L=tuple(G)
            for v in range(n):
                if s>>v&1:L=extend(L,1<<v)
            leaf.append(max(x.bit_count() for x in independent(L)))
        full=(1<<n)-1
        assert all(leaf[s]==s.bit_count()+al[full^s] for s in range(full+1))
        assert all((leaf[full^(1<<i)^(1<<j)]==n)==(not (G[i]>>j&1)) for i,j in combinations(range(n),2))
        rank=al[full];cur={(0,''):1}
        for step in range(n):
            nxt=Counter()
            for (s,path),w in cur.items():
                for v in range(n):
                    if not (s>>v&1):
                        t=s|1<<v;gain=leaf[t]-leaf[s];assert gain in (0,1);nxt[t,path+str(gain)]+=w
            cur=nxt
        hist=Counter({path:w for (_,path),w in cur.items()});assert sum(hist.values())==factorial(n);ranks.append(leaf);flags.append(hist)
    dif=[s for s in range(1<<n) if ranks[0][s]!=ranks[1][s]];assert dif==[full^pair]
    def prefixes(h,k):
        out=Counter()
        for path,w in h.items():out[path[:k]]+=w
        return out
    first=next(k for k in range(n+1) if prefixes(flags[0],k)!=prefixes(flags[1],k));assert first==n-2
    print('labels',n,'subsets per parent',len(al),'distinguishing depths (named, histogram)',dif[0].bit_count(),first,'grades',*[r[dif[0]] for r in ranks],'distinguishing full orders',2*factorial(n-2))

if __name__=='__main__':
    for m in (2,3,4):test(m)
