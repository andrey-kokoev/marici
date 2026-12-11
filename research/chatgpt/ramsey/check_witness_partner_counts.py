"""Prune by partner counts. No witness groups, candidate rows, or SAT in deduction."""
from itertools import combinations
from check_common_neighbor_bounds import derive,V,setup,pair,predict


def step(sites,k,triangle_support=False):
    add={};examples=[]
    def force(e,b):
        if e in k:assert k[e]==b
        else:assert add.setdefault(e,b)==b
    for (u,v),b in k.items():
        pool={w for w in sites if w not in (u,v) and all(k.get(pair(t,w))!= (not b) for t in (u,v))}
        certain={w for w in pool if all(k.get(pair(t,w))==b for t in (u,v))}
        original=pool.copy()
        while True:
            cut=set()
            for w in pool:
                blocked={z for z in pool-{w} if k.get(pair(w,z))==b}
                partners=pool-{w}-blocked
                if blocked&certain or len(partners)<2:cut.add(w)
                elif triangle_support:
                    # A triangle through w in the compatibility graph is necessary.
                    if all(k.get(pair(z,h))==b for z,h in combinations(partners,2)):cut.add(w)
            if not cut:break
            assert not cut&certain;pool-=cut
        assert len(pool)>=3
        for w in sorted(original-pool):
            for t,h in ((u,v),(v,u)):
                if k.get(pair(t,w))==b and pair(h,w) not in k:
                    force(pair(h,w),not b);examples.append(((u,v),w,pair(h,w),not b))
        if len(pool)==3:
            for w in pool:
                for t in (u,v):force(pair(t,w),b)
    return add,examples

if __name__=='__main__':
    sites,_,o,m=setup();start=o|m|predict(V,0);k,_=derive(sites,start)
    for triangle_support in (False,True):
        while True:
            add,ex=step(sites,k,triangle_support);print('triangle support',triangle_support,'known',len(k),'deductions',len(add),'example',ex[:1]);
            if not add:break
            k,rounds=derive(sites,k|add);print('bounds rounds',rounds)
    print('seed entries',sum(pair(v,u) in k for v in V for u in sites if u not in V))
    if len(k)==136:
        assert all(0<sum(k[e] for e in combinations(f,2))<6 for f in combinations(sites,4))
        from check_mark_length_completion import verify_iso
        verify_iso(sites,{e for e in k if k[e]})
