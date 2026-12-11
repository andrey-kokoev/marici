"""Transfer tests on the local C13(1,5) host. No assumption of seed nesting."""
from itertools import combinations, permutations
from collections import Counter
from ramsey_forward_constructor import forward_stages
from ramsey_35_min_nonjoins import adj


def induced(seed,host):
    def extend(p):
        if len(p)==len(seed):yield tuple(p);return
        i=len(p)
        for v in host-set(p):
            if all((j in seed[i])==adj(p[j],v) for j in range(i)):
                yield from extend(p+[v])
    yield from extend([])


def audit():
    V=set(range(13));E={e for e in combinations(sorted(V),2) if adj(*e)};cert=Counter()
    assert all(not all(adj(*e) for e in combinations(q,2)) for q in combinations(V,3))
    for q in combinations(V,5):
        hits=E.intersection(combinations(sorted(q),2));assert hits
        if len(hits)==1:cert.update(hits)
    print('necessary edges, certificate counts:',len(cert),Counter(cert.values()));assert set(cert)==E
    seed=list(forward_stages(3,4,2))[-1];sig=(2,4,0,3,1,5,6,7);stats=Counter();trials=0
    assert all((j in seed[i])==(sig[j] in seed[sig[i]]) for i,j in combinations(range(8),2))
    for p in induced(seed,V):
        f=dict(zip(p,(p[j] for j in sig)));new=tuple(sorted(V-set(p)));hits=0
        for images in permutations(new):
            trials+=1;f.update(zip(new,images))
            hits+=all(adj(i,j)==adj(f[i],f[j]) for i,j in combinations(V,2))
        stats[hits]+=1
    print('embeddings by number of reflection extensions:',stats,'permutations tested:',trials)

if __name__=='__main__':audit()
