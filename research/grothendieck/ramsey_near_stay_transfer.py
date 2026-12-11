"""Near-only component of the one-stay row at variable depth. No child graphs."""
from collections import Counter
from functools import lru_cache
from ramsey_star_center_delta import families, PARENTS


def transfer(I,M,N,depth):
    # Inclusion-exclusion for the existence of one common near witness.
    c=Counter()
    for n in N:
        d=Counter({n:1})
        for u,w in c.items(): d[n|u]-=w
        c.update(d); c=Counter({u:w for u,w in c.items() if w})
    full=(1<<len(M))-1
    masks={s:sum(1<<j for j,m in enumerate(M) if s&m) for s in I}
    ans=[Counter() for _ in range(depth+1)]; peak=width=0
    for u,w in c.items():
        types=Counter(h for s,h in masks.items() if not s&u)
        width=max(width,len(types)); states={(0,0,0):1}
        for step in range(1,depth+1):
            nxt=Counter()
            for (once,twice,pos),v in states.items():
                for h,n in types.items():
                    seen=once|h; rep=twice|(once&h); p=pos or (step if seen==full else 0)
                    nxt[seen,rep,p]+=v*n
            states=nxt; peak=max(peak,len(states))
            for (seen,rep,p),v in states.items():
                if rep==full:ans[step][p]+=w*v
    return [tuple(a[j] for j in range(1,r+1)) for r,a in enumerate(ans)],(len(c),width,peak)


def labeled_four(I,M,N):
    # Scan named first three supports. Count legal fourth labels by bitset on I.
    I=sorted(I); full=(1<<len(I))-1
    avoid={w:sum(1<<i for i,s in enumerate(I) if not s&w) for w in M+N}
    @lru_cache(None)
    def near(u):
        a=0
        for n in N:
            if not u&n:a |= avoid[n]
        return a
    @lru_cache(None)
    def waiting(u):return any(not m&u for m in M)
    @lru_cache(None)
    def final_constraints(xy,xz,yz):
        # Every triple after omitting any one slot must hit each maximum.
        a=full
        for m in M:
            if not (xy&m and xz&m and yz&m):a &= ~avoid[m]
        return a
    ans=Counter()
    for x in I:
        for y in I:
            xy=x|y; zs=near(xy); first=1 if not waiting(x) else 2 if not waiting(xy) else 3
            while zs:
                bit=zs&-zs; zs-=bit; z=I[bit.bit_length()-1]; u=xy|z
                if waiting(u):continue
                ans[first]+=(near(u)&final_constraints(xy,x|z,y|z)).bit_count()
    final_constraints.cache_clear();return tuple(ans[p] for p in (1,2,3,4))

if __name__=='__main__':
    for name,g,s,k in zip('AB',PARENTS,(9,17),(32,8)):
        for arms in ((2,k,2|k),(0,2|k,2|k)):
            h,I,M,_=families(g,s,arms); M=sorted(M); N=sorted(t for t in I if t.bit_count()==M[0].bit_count()-1)
            rows,stats=transfer(I,M,N,4)
            assert rows[3]=={('A',256):(670781,180363,0),('B',256):(663839,177645,0),('A',260):(608248,183252,0),('B',260):(574836,173308,0)}[name,len(I)]
            assert rows[4]==labeled_four(I,M,N)
            print(name,len(I),'r3/r4',rows[3:], 'domains/peak types/peak states per domain',stats,flush=True)
