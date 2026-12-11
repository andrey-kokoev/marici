"""Recover a two-carry counterexample from binary splits, not from a cover row.
For a free nonneighbor graph B, the exponent for independent T is the number
of pins whose type avoids T. Its multiset comes from splitting two binary
digits. Assign these exponents in inclusion order, then invert to find the
unique type multiplicities, rejecting negative ones. See the accompanying note.
"""
from collections import Counter
from math import comb, factorial, prod
from ramsey_cover_union_mobius import shapes, independent_masks
from ramsey_native_finish import orbit_size


def splits(a,steps):
    options={tuple(i for i in range(a.bit_length()) if a>>i&1)}
    for _ in range(steps):
        options={tuple(sorted(old[:i]+old[i+1:]+(x-1,x-1)))
                 for old in options for i,x in enumerate(old) if x}
    return options


def profiles(types,exps):
    # c[x] counts pins with independent neighborhood exactly x. If g[T]
    # counts pins avoiding T, the upper count sum_{x superset S} c[x] is
    # sum_{T subset S} (-1)^|T| g[T]. Invert these upper counts downwards.
    types=sorted(types,key=lambda t:(t.bit_count(),t));g={};upper={};left=Counter(exps)
    def visit(i):
        if i==len(types):
            c={}
            for t in reversed(types):
                v=upper[t]-sum(w for x,w in c.items() if x&t==t)
                if v<0:return
                c[t]=v
            yield c;return
        t=types[i];subsets=[s for s in types[:i] if s&t==s]
        for e in left:
            if not left[e] or (not i and e!=max(exps)) or any(g[s]<e for s in subsets):continue
            h=(-1)**t.bit_count()*e+sum((-1)**s.bit_count()*g[s] for s in subsets)
            if h<0:continue
            left[e]-=1;g[t]=e;upper[t]=h
            yield from visit(i+1)
            left[e]+=1
    yield from visit(0)


def main():
    a,b,ell=2622,9,4
    assert b-a.bit_count()==2 and 2**(ell-1)<b
    weights=Counter();attach=Counter();solutions=Counter()
    for graph in shapes(ell):
        ts=independent_masks(graph)
        if len(ts)!=b:continue
        for exps in splits(a,2):
            p=max(exps)
            for counts in profiles(ts,exps):
                g={d:sum(v for x,v in counts.items() if not x&d) for d in ts}
                assert sorted(g.values())==list(exps) and sum(2**e for e in g.values())==a
                all_hit=all(g[1<<i]<p for i in range(ell))
                w=orbit_size(graph)*(factorial(p)//prod(factorial(v) for v in counts.values()))
                weights[p,all_hit]+=w;solutions[graph,p]+=1
                for d in ts:
                    q=b+sum(not x&d for x in ts)
                    attach[p,q]+=w*(1<<g[d])
    assert weights=={(10,True):302400,(11,True):1995840}
    m=a.bit_length()-1; gap,rem=divmod(b*m*weights[m-1,True],weights[m,True]);assert not rem
    t=m-1+gap;n=t+ell
    top=comb(n,ell)*sum((-1)**(t-p)*comb(t,p)*b**(t-p)*w for (p,_),w in weights.items());assert top==0
    # Five triangle-free nonneighbors have at least 1+5+(10-6)=10 independent
    # sets. Thus at the next degree precisely one nonneighbor is excluded.
    s=t-1;blocks=Counter()
    for (p,q),v in attach.items():
        blocks[q]+=comb(n,ell+1)*(ell+1)*(-1)**(1+s-p)*comb(s,p)*q**(s-p)*v
    assert all(v<0 for v in blocks.values())
    print('Profiles per shape and pin count:',dict(solutions));print('Weights:',dict(weights))
    print('k:',n+1,'highest degree:',t,'coefficient:',top)
    print('Next degree:',s,'contributions by q:',dict(sorted(blocks.items())),'sum:',sum(blocks.values()))


if __name__=='__main__':main()
