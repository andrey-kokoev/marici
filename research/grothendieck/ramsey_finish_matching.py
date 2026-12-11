"""Exact labeled-arm finish state by partial matchings. No endpoint catalogue input.
Bits of a state index independent subsets of the named core (bit i means subset i).
"""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from ramsey_r36_root_fractional import parents, extensions, key


class Finish:
    def __init__(self,g,k,d):
        self.g=g; self.n=n=len(g); self.d=d; self.slack=k-1-d
        self.I=I=[s for s in range(1<<n) if all(not (s&g[v]) for v in range(n) if s>>v&1)]
        assert max(map(int.bit_count,I))<=k-2 and self.slack>=0
        self.all=sum(1<<s for s in I); self.start=sum(1<<s for s in I if s.bit_count()<=self.slack)
        self.contains=[sum(1<<s for s in I if s>>v&1) for v in range(n)]
        self.maxarms=[s for s in I if all((s>>v&1) or (s&g[v]) for v in range(n))]

    def step(self,m,arm):
        ans=m
        while arm:
            bit=arm&-arm; arm-=bit
            ans|=(m<<bit)&self.contains[bit.bit_length()-1]
        return ans

    def last(self,m):
        # Bit j names the legal arm I[j]. For a missing X, the last slot must
        # take a vertex v with X-v already matchable, or X can never be covered.
        if not hasattr(self,'arm_hits'):
            self.arm_hits={x:sum(1<<j for j,s in enumerate(self.I) if x&s) for x in self.I}
        ok=(1<<len(self.I))-1
        for x in self.I:
            if (m>>x)&1:continue
            repair=0;z=x
            while z:
                bit=z&-z;z-=bit
                if (m>>(x-bit))&1:repair|=bit
            ok &= self.arm_hits[repair]
            if not ok:break
        return ok

    def witness(self):
        # Existential query only: enlarge each arm to a maximal independent set.
        # Optimistic test: if even unlimited-choice slots cannot finish, no legal slots can.
        stats=[0,0,0]; top=(1<<self.n)-1
        @lru_cache(None)
        def viable(m,t):
            for _ in range(t):m=self.step(m,top)
            return m==self.all
        @lru_cache(None)
        def dfs(m,t):
            stats[0]+=1
            if not viable(m,t):stats[1]+=1;return None
            if t==0:return ()
            if t==1:
                ok=self.last(m)
                return (self.I[(ok&-ok).bit_length()-1],) if ok else None
            seen=set()
            for s in self.maxarms:
                nxt=self.step(m,s)
                if nxt in seen:stats[2]+=1;continue
                seen.add(nxt);rest=dfs(nxt,t-1)
                if rest is not None:return (s,)+rest
            return None
        ans=dfs(self.start,self.d); states=dfs.cache_info();dfs.cache_clear();viable.cache_clear()
        return ans,states.misses,states.hits,stats[2]

    def check_word(self,arms):
        assert len(arms)==self.d and all(s in self.I for s in arms)
        return all(sum(not(x&s) for s in arms)+x.bit_count()<=self.d+self.slack for x in self.I)


def levels34():
    levels=[{0:()}]
    for _ in range(8):
        nxt={}
        for g in levels[-1].values():
            for h in extensions(g):nxt.setdefault(key(h),h)
        levels.append(nxt)
    return levels


def rebuild(g,arms):
    n=len(g);d=len(arms);root=n+d
    h=tuple(g[i]|sum(1<<(n+j) for j,s in enumerate(arms) if s>>i&1) for i in range(n))+tuple(s|(1<<root) for s in arms)+(((1<<d)-1)<<n,)
    return h


def check_graph(g,k):
    for size,sign in [(3,1),(k,0)]:
        assert not any(all((g[x]>>y&1)==sign for x,y in combinations(t,2)) for t in combinations(range(len(g)),size))


def main():
    levels=levels34(); assert not any(extensions(g) for g in levels[-1].values())
    # A strict merger on named labels. Edge a-d, b and c isolated, k=5, d=3.
    control=Finish((8,0,0,1),5,3); masks=[]
    for p in [(0,14),(1,8)]:
        m=control.start
        for s in p:m=control.step(m,s)
        sig=control.last(m);masks.append(sig)
        assert sig==sum(1<<j for j,s in enumerate(control.I) if control.check_word(p+(s,)))
    assert masks[0]==masks[1]==sum(1<<j for j,s in enumerate(control.I) if s&6)
    for k,n,d,gs in [(5,8,4,levels[8].values()),(6,13,4,parents(13,levels)),(6,12,5,parents(12,levels))]:
        totals=[0]*3;positive=0
        for g in gs:
            f=Finish(g,k,d);w,*stats=f.witness();totals=[a+b for a,b in zip(totals,stats)]
            if k==5:
                from ramsey_r35_root_contacts import audit
                ref,ex=audit(g);assert (w is not None)==(ex is not None)
                # Compare exact named last-arm responses for *every* 3-arm prefix
                # up to order; both rules are invariant under prefix permutations.
                hit={x:sum(1<<i for i,s in enumerate(f.I) if x&s) for x in f.I}
                passed=0
                for prefix in combinations_with_replacement(f.I,3):
                    expected=(1<<len(f.I))-1
                    for x in f.I:
                        used=x.bit_count()+sum(not(x&s) for s in prefix)
                        if used>4:expected=0;break
                        if used==4:expected&=hit[x]
                    m=f.start
                    for s in prefix:m=f.step(m,s)
                    actual=f.last(m);assert actual==expected
                    passed+=sum(bool(actual>>j&1) for j in range(f.I.index(prefix[-1]),len(f.I)))
                assert passed==ref[-1];print('control: complete 4-arm multisets',passed,flush=True)
            if w is not None:
                assert f.check_word(w);check_graph(rebuild(g,w),k);positive+=1
            if k==6:assert w is None
        print(k,n,d,'cores',len(gs),'positive',positive,'states, cache hits, equal children',totals,flush=True)
    for g in parents(12,levels):
        f=Finish(g,6,4);w,*_=f.witness()
        if w is not None:
            assert f.check_word(w);check_graph(rebuild(g,w),6);print('17 witness',g,w,flush=True);break
    else:raise AssertionError('missing 17 witness')


if __name__=='__main__':main()
