"""Check boundary conservation against orientations read from completed arm links."""
from collections import Counter
from itertools import permutations
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from check_square_incidence_lift import select_band,lift


def boundary(cycle):
    z=Counter()
    for a,b in zip(cycle,cycle[1:]+cycle[:1]):
        z[min(a,b),max(a,b)]+=1 if a<b else -1
    return z


def audit():
    seed,_=two_arm_step(initial_pair());stats=Counter()
    for a,r in enumerate(seed):
        for h in r:
            m=a,h;n,=seed[h]-{a};b,=seed[n]-{h};w,=seed[a]&seed[b]
            g,_,_=shared_square(seed,m);C={i for i,r in enumerate(g) if len(r)==3};U=set(range(8))-C;x,=C-set(range(5));mate={c:next(iter(g[c]&U)) for c in C}
            outer=boundary([a,h,n,b,w]);rest=boundary([a,h,n,b,x])
            for earlier in (set(range(5)),{a,h,n,b,x}):
                F=select_band(g,m,earlier);G,_=lift(g,F,(3,5));outside=set(range(len(G)))-set(range(8));arm={c:next(iter(G[c]&outside)) for c in C}
                cycle=[a]
                for _ in range(3):
                    u=cycle[-1];v,=[d for d in g[u]&C if mate[d] in G[arm[u]]];cycle.append(v)
                assert len(set(cycle))==4 and mate[a] in G[arm[cycle[-1]]]
                delta=outer.copy();delta.subtract(rest);delta.subtract(boundary(cycle))
                err=sorted(abs(v) for v in delta.values() if v);assert err==([] if w in earlier else [2]*4);stats[tuple(err)]+=1
    print('nonzero absolute boundary errors:',stats)

if __name__=='__main__':audit()
