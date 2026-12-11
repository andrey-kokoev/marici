"""External audit of the two residual ties AFTER fixing the pentagon batch.
Use the catalogue only for comparison. Never call this from a write rule.
"""
from itertools import combinations,product
from check_seed_copy_batch import build
from check_parent_twin_scan import batches,scan,np,sys


def audit(path):
    base,_,_,_,trace=build();vs=(15,16);options=[set(next(iter(ties))) for _,_,ties in trace];patterns={}
    for ks in product(*[sorted(o) for o in options]):
        g=[r.copy() for r in base]
        for v,o,i in zip(vs,options,ks):
            for j in g[v]&o:g[j].remove(v)
            g[v]-=o;g[v].add(i);g[i].add(v)
        patterns[ks]=np.array([sum(1<<i for i in r) for r in g])
    w=1<<np.arange(24);hits={}
    for start,H in batches(path):
        ms=H@w
        for ks,G in patterns.items():
            if ks in hits:continue
            # 13 has red degree ten already and cannot take another contact:
            # all ten incident red edges are full, and its neighborhood contains a blue four.
            r,img,_=scan(ms,G,False,2)
            if r>=0:
                assert all(bool(H[r,img[i],img[j]])==bool(G[i]>>j&1) for i,j in combinations(range(len(G)),2))
                hits[ks]=start+r+1
    print('witness lines',hits,'absent',sorted(patterns.keys()-hits.keys()))
    assert set(hits)=={(5,7),(12,11)}

if __name__=='__main__':audit(sys.argv[1])
