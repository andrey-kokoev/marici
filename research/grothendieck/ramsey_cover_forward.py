"""Forward kernel on cover templates; no destination graph in transitions."""
from collections import Counter
from itertools import permutations,product
from math import comb,prod,factorial
from pathlib import Path
import json
from functools import lru_cache


def independent_sets(H):
    I=[0]
    for i,row in enumerate(H):I += [s|1<<i for s in I if not s&row]
    return I

def bit_indices(mask):return (i for i in range(mask.bit_length()) if mask>>i&1)

@lru_cache(None)
def canon(H,cs):
    k=len(H); best=None
    for p in permutations(range(k)):
        def ren(s):return sum(1<<j for j,i in enumerate(p) if s>>i&1)
        h=tuple(ren(H[i]) for i in p); c=tuple(sorted((ren(s),v) for s,v in cs));key=(h,c)
        if best is None or key<best:best=key
    return best

def rebase(H,c):
    # Outside vertices have no mutual edges. Each selected outside type is
    # included wholesale in a minimum cover; partial selection is redundant.
    cand=[];low=len(H)+1
    for t in independent_sets(H):
        cost=len(H)-t.bit_count()+sum(v for s,v in c.items() if s&t)
        if cost<low:low=cost;cand=[t]
        elif cost==low:cand.append(t)
    keys=[]
    for t in cand:
        old=[i for i in range(len(H)) if not t>>i&1];more=[s for s,v in sorted(c.items()) if s&t for _ in range(v)]
        def rem(s):return sum(1<<j for j,i in enumerate(old) if s>>i&1)
        def across(i):return sum(1<<(len(old)+j) for j,s in enumerate(more) if s>>i&1)
        h=tuple(rem(H[i])|across(i) for i in old)+tuple(rem(s) for s in more);cs=Counter()
        for s,v in c.items():
            if not s&t:cs[rem(s)]+=v
        for i in bit_indices(t):cs[rem(H[i])|across(i)]+=1
        keys.append(canon(h,tuple(sorted(cs.items()))))
    return min(keys)

def kernel(key,maxcover):
    H,cs=key;k=len(H);out=Counter()
    for D in independent_sets(H):
        for js in product(*(range(1 if D&s else c+1) for s,c in cs)):
            h=tuple(r|((D>>i&1)<<k) for i,r in enumerate(H))+(D,);c=Counter()
            for (s,v),j in zip(cs,js):
                if v-j:c[s]+=v-j
                if j:c[s|1<<k]+=j
            # Omit out-of-strip children before computing their chart.
            if not any(len(h)-t.bit_count()+sum(v for s,v in c.items() if s&t)<=maxcover for t in independent_sets(h)):continue
            dest=rebase(h,c);out[dest]+=prod(comb(v,j) for (_,v),j in zip(cs,js))
    return out

def from_graph(g):
    I=independent_sets(g);x=max(I,key=int.bit_count);C=[i for i in range(len(g)) if not x>>i&1]
    def rem(s):return sum(1<<j for j,i in enumerate(C) if s>>i&1)
    return rebase(tuple(rem(g[i]) for i in C),Counter(rem(g[i]) for i in bit_indices(x)))

def label_order_test():
    # Fixed parent path 0-1-2 plus two edges. Extend one of the twin leaves.
    g=(2,5,2,16,8,64,32)
    def first(h):
        I=independent_sets(h);a=max(map(int.bit_count,I))
        return min(tuple(i for i in range(len(h)) if not s>>i&1) for s in I if s.bit_count()==a)
    assert first(g)==(1,3,5);keys=[]
    for u,K in ((0,(0,1,3,5)),(2,(0,2,3,5))):
        h=tuple(r|((i==u)<<7) for i,r in enumerate(g))+(1<<u,)
        assert first(h)==K;keys.append(from_graph(h))
    assert keys[0]==keys[1]

def main():
    label_order_test()
    from ramsey_reachable_word_basis import code,delete,aut
    data=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());eight=list(map(tuple,data['parent_adjacency']));nine=list(map(tuple,data['child_adjacency']))
    seven={code(delete(g,i)) for g in eight for i in range(8)}
    def keys(gs,n):return {g:from_graph(g) for g in gs if n-max(map(int.bit_count,independent_sets(g)))<=4}
    a=keys(seven,7);b=keys(eight,8);c=keys(nine,9);pop=Counter({v:factorial(7)//aut(g) for g,v in a.items()});assert len(pop)==len(a)
    r7={v:kernel(v,4) for v in pop};ref={v:Counter() for v in pop}
    for g,v in b.items():
        for p,num in Counter(code(delete(g,i)) for i in range(8)).items():
            m,rem=divmod(num*aut(p),aut(g));assert not rem;ref[a[p]][v]+=m
    assert r7==ref
    p8=Counter();
    for u,row in r7.items():
        for v,m in row.items():p8[v]+=pop[u]*m
    assert p8=={v:factorial(8)//aut(g) for g,v in b.items()}
    ref={v:Counter() for v in p8}
    for i,j,w in data['entries_parent_child_weight']:
        if nine[j] in c:ref[b[eight[i]]][c[nine[j]]]+=w
    p9=Counter()
    for u,weight in p8.items():
        row=kernel(u,4);assert row==ref[u]
        for v,m in row.items():p9[v]+=weight*m
    assert p9=={v:factorial(9)//aut(g) for g,v in c.items()}
    for table in (r7,ref):print('parents, transitions, four-stay transitions:',len(table),sum(map(len,table.values())),sum(len(v[0])==4 for r in table.values() for v in r),flush=True)

if __name__=='__main__':main()
