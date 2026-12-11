"""One fixed two-stride polygon chart for both writes. Choose its size at
first use, without calling the order-13 boundary or reading either output.
This is a restricted chart search, not a uniqueness claim for planar PGA.
"""
from itertools import combinations, count, product
from check_certified_frontier_chain import boundary
from check_frontier_local_writes import frontier, write_step
from check_upper_pga_rotor_delta import marked_embeddings


def extend(g, mark, tag, k, target, n, near, f):
    old = frozenset(f.values()); vacant = set(range(n))-old
    paths = sorted(frontier(g,mark,tag))
    choices = [[t for t in vacant if not any(near(t,v) for v in old)]]
    choices += [[t for t in vacant if near(t,f[a]) and near(t,f[b])] for a,_,b in paths]
    for roles in product(*choices):
        if len(set(roles)) != len(roles): continue
        for extra in combinations(vacant-set(roles), target-len(old)-len(roles)):
            new = roles+extra; sites = old.union(new)
            if any(not any(near(t,v) for v in old) for t in extra): continue
            def pairs(q): return combinations(q,2)
            if any(all(near(i,j) for i,j in pairs(q)) for q in combinations(sites,3)): continue
            if any(not any(near(i,j) for i,j in pairs(q)) for q in combinations(sites,k)): continue
            # A new first link needs a second-clique witness if its sign is changed.
            if any(not any(all(not near(u,v) for u,v in pairs((i,j)+r) if (u,v)!=(i,j))
                           for r in combinations(sites-{i,j},k-2))
                   for i,j in pairs(sites) if near(i,j) and (i not in old or j not in old)): continue
            yield {**f, **{len(f)+i:t for i,t in enumerate(new)}}


def contact(n,d): return lambda a,b:(a-b)%n in {1,n-1,d,n-d}


def first_charts(g,m,N):
    # Preserve the ordered strides of the two turns related by rotation in
    # the regular seed. This is a chart convention, not a Ramsey condition.
    (b,w,a), = frontier(g,m,None); h=m[1]; v,=g[h]-{a}
    for n in count(N):
        hits=[]
        for d in range(2,n//2+1):
            near=contact(n,d)
            for f in marked_embeddings(g,m,near,n):
                if (f[w]-f[b]-f[h]+f[a])%n or (f[a]-f[w]-f[v]+f[h])%n: continue
                hits.extend((n,d,f,F) for F in extend(g,m,None,4,N,n,near,f))
        if hits: return hits


def point_sum(sites,n):
    # The two ideal coordinates of the point bivector form one complex number.
    # Reduce its exact polynomial in zeta modulo 1+z+...+z^(n-1) (prime n).
    assert n>2 and all(n%i for i in range(2,int(n**0.5)+1))
    b=[int(j in sites) for j in range(n)]
    return (sum(b), *(v-b[-1] for v in b[:-1]))


def recover(delta):
    weight,*coeff=delta; n=len(delta)
    last,rem=divmod(weight-sum(coeff),n); assert rem==0
    b=[v+last for v in coeff]+[last]; assert set(b)<={0,1}
    return {i for i,v in enumerate(b) if v}


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    N,zero,two=boundary(seed,4); assert not zero and not two
    for a in seed:
        for h in seed[a]:
            m=a,h
            (n,d,f,F),=first_charts(seed,m,N)
            near=contact(n,d)
            def graph(frame): return {i:{j for j in frame if near(t,frame[j])} for i,t in frame.items()}
            g=graph(F); tag=len(f)
            M,zero,two=boundary(g,5); assert not zero and not two
            H,=extend(g,m,tag,5,M,n,near,F)
            assert all(H[i]==F[i] for i in F) and all(F[i]==f[i] for i in f)
            for before,after in ((f,F),(F,H)):
                A=point_sum(set(before.values()),n); B=point_sum(set(after.values()),n)
                delta=tuple(b-a for a,b in zip(A,B))
                assert recover(delta)==set(after.values())-set(before.values())
            # Compare with the two independent local writes only after both geometric writes.
            ref,s=write_step(seed,m,None,4,N); assert not s[-1] and ref==g
            ref,s=write_step(ref,m,tag,5,M); assert not s[-1] and ref==graph(H)
            if m==(0,1):print('chart',n,d,'seed',sorted(f.items()),'deltas',sorted(set(F.items())-set(f.items())),sorted(set(H.items())-set(F.items())))
    print('Ten marks: unique minimum first chart and unique fixed-chart extension; all signs agree.')

if __name__=='__main__':audit()
