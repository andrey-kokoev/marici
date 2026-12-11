"""First stay, fourth maximum <=5 on the eight-label tie. Sum out the first
support using signed deletion queries; z marks the final degree. No first-row loop.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations,product
from ramsey_local_witness_weights import PARENTS


def predict(g):
    n=len(g);full=(1<<n)-1;r=1<<n
    def layer(k):return [sum(1<<i for i in q) for q in combinations(range(n),k) if all(not g[i]>>j&1 for i,j in combinations(q,2))]
    layers={k:layer(k) for k in (2,3,4)};I=[0]+[1<<i for i in range(n)]+sum(layers.values(),[]) # possible future supports only; alpha=4
    L=sum(layers.values(),[]);ix={x:i for i,x in enumerate(L)};miss={k:[sum(1<<ix[x] for x in xs if not x&u) for u in range(r)] for k,xs in layers.items()};must=miss[4][0]
    @lru_cache(None)
    def free(d):
        if not d:return 1
        v=d&-d;return free(d^v)+free(d&~(v|g[v.bit_length()-1]))
    @lru_cache(None)
    def hit(d,tests):
        if not tests:return free(d)
        t=tests&-tests;x=L[t.bit_length()-1]
        if not x&d:return 0
        return hit(d,tests^t)-hit(d&~x,tests^t)
    # Each triangle-free pattern on 4 new labels: root plus three future labels.
    # Result depends on which future slot is marked. Compute for each named pattern.
    out=Counter();patterns={};terms=0
    for q in range(7):
        pairs=[(0,1),(0,2),(1,2)];pos=[(i,j) for k,(i,j) in enumerate(pairs) if q>>k&1];neg=[ij for ij in pairs if ij not in pos]
        for e in range(8):
            if any(e>>i&e>>j&1 for i,j in pos):continue
            forced=[i for i in range(3) if e>>i&1];lift=[(i,j) for i,j in neg if not (e&((1<<i)|(1<<j)))];rootdeg=(e>>2&1)+sum(j==2 for i,j in pos);bins=Counter();signature=Counter()
            for S in product(I,repeat=3):
                if any(S[i]&S[j] for i,j in pos) or any(miss[4][S[i]|S[j]] for i,j in neg):continue
                union=S[0]|S[1]|S[2]
                if not q and miss[3][union]:continue
                ban=0
                for i in forced:ban|=S[i]
                need=must
                for i,j in lift:need|=miss[3][S[i]|S[j]]
                if not q and not e:need|=miss[2][union]
                signature[full^ban,need,rootdeg+S[2].bit_count()]+=1
            for (d,need,k),w in signature.items():bins[k]+=w*hit(d,need)
            terms+=len(signature);out.update(bins);patterns[q,e]=bins
    stats=(len(patterns),terms,hit.cache_info().currsize,free.cache_info().currsize)
    return out,stats,patterns


def replay(g):
    from ramsey_summed_layer_probe import data
    from ramsey_gain_antichain import independent,extend
    I=independent(g);M=[x for x in I if x.bit_count()==4];out=Counter();low=0
    for s in I:
        if not all(s&m for m in M):continue
        h=extend(g,s)
        for t in independent(h):
            _,a,_,T=data(extend(h,t))
            for (i,j,d),w in T.items():
                if a+i+j==5:out[d]+=w
                elif a+i+j<5:low+=w
    assert not low;return out

if __name__=='__main__':
    import argparse,time,tracemalloc
    p=argparse.ArgumentParser();p.add_argument('--memory',action='store_true');args=p.parse_args()
    for g in PARENTS:
        if args.memory:tracemalloc.start()
        start=time.perf_counter();poly,stats,_=predict(g);tm=time.perf_counter()-start;peak=tracemalloc.get_traced_memory()[1] if args.memory else None
        if args.memory:tracemalloc.stop()
        assert poly==replay(g);print('coefficients',sorted(poly.items()),'sum',sum(poly.values()),'patterns, grouped terms, hit cache, free cache',stats,'seconds',tm,'peak bytes',peak,flush=True)
