"""Two-arrow transfer on a rebased child. For fixed second old support U compile
Boolean restrictions on S; count them by first degree without listing pairs.
Then test a surviving fiber for a third arrow against direct growth.
"""
from functools import lru_cache,reduce
from collections import Counter,defaultdict
from ramsey_symbolic_orbit_weights import Algebra
from ramsey_parent_kernel_probe import extend
from ramsey_top_grade_merge import after


def calc(H):
    n=len(H);I=[0]
    for i,v in enumerate(H):I += [s|(1<<i) for s in I if not s&v]
    I=tuple(I);a=max(s.bit_count() for s in I);lay={k:[s for s in I if s.bit_count()==k] for k in range(a+1)}
    D=Algebra(n);And=D.conj;Not=D.neg;bit=[D.node(i,0,1) for i in range(n)]
    independent=reduce(And,(Not(And(bit[i],bit[j])) for i in range(n) for j in range(i) if H[i]>>j&1),1)
    @lru_cache(None)
    def avoid(x):return reduce(And,(Not(bit[i]) for i in range(n) if x>>i&1),1)
    stay=reduce(And,(Not(avoid(x)) for x in lay[a]),1)
    @lru_cache(None)
    def degree(f,i):
        if i==n:return (f,)
        idx,l,h=D.nodes[f];L=degree(l if idx==i else f,i+1);R=degree(h if idx==i else f,i+1)
        return tuple(x+y for x,y in zip(L+(0,),(0,)+R))
    groups=defaultdict(list)
    for u in I:
        hitsmax=all(u&x for x in lay[a])
        for pos in (0,1):
            legal=And(independent,avoid(u) if pos else 1)
            for i in (0,1):
                g=a+i;base=And(legal,Not(stay) if i else stay)
                # No new negative (g+1)-set with the second label alone, or both.
                cond=int(i==1 or hitsmax)
                if not pos:
                    for x in lay.get(g-1,[]):
                        if not u&x:cond=And(cond,Not(avoid(x)))
                for j in (0,1):
                    f=And(base,Not(cond) if j else cond)
                    if f:groups[pos,i,j,u.bit_count()+pos,f].append(u)
    counts=Counter()
    for (pos,i,j,d,f),us in groups.items():
        for b,k in enumerate(degree(f,0)):
            if k:counts[pos,b,i,d,j]+=len(us)*k
    return I,a,D,groups,counts


def verify(H):
    I,a,D,groups,counts=calc(H);n=len(H);ref=Counter();M=[x for x in I if x.bit_count()==a]
    for s in I:
        i=int(any(not s&x for x in M));L=after(I,s,n);N=[x for x in L if x.bit_count()==a+i]
        for t in L:ref[t>>n,s.bit_count(),i,t.bit_count(),int(any(not t&x for x in N))]+=1
    assert counts==ref
    print('supports',len(I),'legal pairs',sum(ref.values()),'nonempty output bins',len(ref),'grouped fibers',len(groups),'40/48 slice',sum(ref[p,1,0,2,0] for p in (0,1)),flush=True)
    def third(u,f,pos):
        out=Counter()
        for s in I:
            if s.bit_count()!=1 or not D.eval(f,s):continue
            K=after(after(I,s,n),u|(pos<<n),n+1);g=max(x.bit_count() for x in K);mx=[x for x in K if x.bit_count()==g]
            for v in K:out[v.bit_count(),int(any(not x&v for x in mx))]+=1
        return out
    # Look for a failure in the 40/48 slice, with both new labels negative.
    for (pos,i,j,d,f),us in groups.items():
        if (pos,i,j,d)!=(0,0,0,2) or len(us)<2:continue
        candidates=[s for s in I if s.bit_count()==1 and D.eval(f,s)]
        if not candidates:continue
        k=third(us[0],f,pos)
        for u in us[1:]:
            h=third(u,f,pos)
            if h!=k:
                diff=next(t for t in sorted(k|h) if k[t]!=h[t]);print('collision: U, Uprime, identical first supports (all degrees), singleton S, third bin and counts',us[0],u,sum(bool(D.eval(f,s)) for s in I),candidates,diff,k[diff],h[diff],flush=True);return
    print('no collision in selected slice',flush=True)

if __name__=='__main__':
    path=tuple(sum(1<<j for j in range(8) if abs(i-j)==1) for i in range(8))
    for attachment in [5,65]:print('root attachment',attachment);verify(extend(path,attachment))
