"""Complete first-stay, final-grade-five cell. All signs on the last three
labels and all contacts with the first root are summed. Signed terms carry a
union of missed witnesses; the residual graph and traced tests suffice locally.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations,permutations,product
from ramsey_stay_sandwich import minimal,PARENTS,independent
from ramsey_gain_antichain import extend
from ramsey_summed_layer_probe import data


def canon(adj,tests):
    n=len(adj);blocks={}
    for i in range(n):blocks.setdefault((adj[i].bit_count(),tuple(sorted(x.bit_count() for x in tests if x>>i&1))),[]).append(i)
    def encode(p):
        def mv(x):return sum(1<<j for j,v in enumerate(p) if x>>v&1)
        return tuple(mv(adj[i]) for i in p),tuple(sorted(map(mv,tests)))
    return min(encode(sum(ps,())) for ps in product(*(permutations(blocks[t]) for t in sorted(blocks))))

@lru_cache(None)
def local(key):
    g,tests=key;I=independent(g);P=[sum(1<<j for j,t in enumerate(I) if not s&t) for s in I];N=[sum(1<<j for j,t in enumerate(I) if all(x&(s|t) for x in tests)) for s in I]
    def tri(A,B,C):
        count=0
        for i,js in enumerate(A):
            while js:
                j=js&-js;js-=j;count+=(B[i]&C[j.bit_length()-1]).bit_count()
        return count
    return tri(N,N,N),tri(P,N,N),tri(P,P,N)

def cell(g,export_terms=False):
    n=len(g);r=1<<n;I=independent(g);M=[x for x in I if x.bit_count()==4];T=[x for x in I if x.bit_count()==3];Y=[x for x in I if x.bit_count()==2];signed=Counter();bare=Counter();twos=Counter();initial=0
    for s in I:
        if not all(s&x for x in M):continue
        initial+=1;maxima=M+[r|x for x in T if not(s&x)];witness=T+[r|x for x in Y if not(s&x)]
        @lru_cache(None)
        def restrict(u):
            tests=minimal(x&~u for x in maxima)
            if 0 in tests:return None
            # Positive contacts involving the first root are its chosen row s.
            sites=[i for i in range(n+1) if not u>>i&1]
            def mv(mask):return sum(1<<j for j,i in enumerate(sites) if mask>>i&1)
            adj=tuple(mv(s if i==n else g[i]|(r if s>>i&1 else 0)) for i in sites)
            return canon(adj,tuple(map(mv,tests)))
        bare[restrict(0)]+=1;co={0:1}
        for x in witness:
            for u,w in tuple(co.items()):co[u|x]=co.get(u|x,0)-w
            co={u:w for u,w in co.items() if w}
        for u,w in co.items():
            key=restrict(u)
            if key is not None:signed[key]+=w
        # Audit the second-order term BEFORE higher cancellations.
        for x,y in combinations(witness,2):
            key=restrict(x|y)
            if key is not None:twos[int(bool(x&r))+int(bool(y&r)),key]+=1
        restrict.cache_clear()
    if export_terms:return bare,signed
    pair=[sum(v*local(k)[0] for (t,k),v in twos.items() if t==i) for i in range(3)]
    vals=[sum(w*local(k)[0] for k,w in signed.items() if w)]+[sum(w*local(k)[j] for k,w in bare.items()) for j in [1,2]]
    return initial,vals,sum(x*w for x,w in zip(vals,[1,3,3])),pair,{k for k,w in signed.items() if w}|set(bare)

def replay(g):
    # Independent verification: first and second rows are named; count the two
    # remaining arrows by directly testing legal supports. No union coefficients.
    I=independent(g);M=[x for x in I if x.bit_count()==4];final=Counter();prior=Counter()
    for s in I:
        if not all(s&x for x in M):continue
        H=extend(g,s)
        for t in independent(H):
            _,a,C,T=data(extend(H,t))
            for (i,d),v in C.items():prior[a+i]+=v
            for (i,j,d),v in T.items():final[a+i+j]+=v
    return prior,final

if __name__=='__main__':
    sets=[]
    for g in PARENTS:
        n,v,total,pair,keys=cell(g);pr,fr=replay(g);assert pr[4]==fr[4]==0 and total==fr[5];sets.append(keys);print('first rows, <=5 per new pattern, final grade 5, pair corrections, keys',n,v,total,pair,len(keys),flush=True)
    print('shared kernel keys',len(set.intersection(*sets)),'of',len(set.union(*sets)))
