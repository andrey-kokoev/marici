"""Compare first supports on a path by degree-refined future arrows. Propagate
named top grades separately from the legal-support list. Check against full grades.
"""
from collections import Counter,defaultdict
from itertools import combinations


def after(I,s,n):return I+tuple(x|(1<<n) for x in I if not x&s)

def topstep(a,A,B,s,n):
    lifted=tuple(x|(1<<n) for x in A if not x&s)
    return (a+1,lifted) if lifted else (a,A+tuple(x|(1<<n) for x in B if not x&s))

def trial(n,diagnose=False):
    I=tuple(x for x in range(1<<n) if not x&(x<<1));a=max(x.bit_count() for x in I)
    A,B,C=[tuple(x for x in I if x.bit_count()==k) for k in [a,a-1,a-2]];groups=defaultdict(list);sources={}
    for s in I:
        if s>int(f'{s:0{n}b}'[::-1],2):continue
        g,M=topstep(a,A,B,s,n);L=after(I,s,n);assert set(M)=={x for x in L if x.bit_count()==g}
        profile=Counter((t.bit_count(),int(any(not(t&x) for x in M))) for t in L)
        groups[g,tuple(sorted(profile.items()))].append(s);sources[s]=(g,M,L)
    collisions=[ss for ss in groups.values() if len(ss)>1];print('P',n,'representatives',len(sources),'profiles',len(groups),'ties',collisions,flush=True)
    def two(s,ablate=False):
        g,M,L=sources[s];b=1<<n
        # Near-top after step one: grade g-1 consists of old blades and lifted grade g-2.
        near=(A if g==a+1 else B)+tuple(x|b for x in (B if g==a+1 else (() if ablate else C)) if not x&s)
        if not ablate:assert set(near)=={x for x in L if x.bit_count()==g-1}
        out=Counter();false=0;first=None
        for t in L:
            gg,Z=topstep(g,M,near,t,n+1);LL=after(L,t,n+1)
            if not ablate:assert set(Z)=={x for x in LL if x.bit_count()==gg}
            for u in LL:
                gain=int(any(not u&x for x in Z));key=(t.bit_count(),gg-g,u.bit_count(),gain);out[key]+=1
                if ablate and not gain and any(not(u&x) and x.bit_count()==gg for x in LL):
                    false+=1
                    if first is None:first=(s,t,u,gg)
        return out,false,first
    for ss in collisions:
        s=ss[0];Z,_,_=two(s)
        for h in ss[1:]:
            W,_,_=two(h);dif=[k for k in sorted(W|Z) if W[k]!=Z[k]];print('suffix comparison',s,h,(dif[0],Z[dif[0]],W[dif[0]]) if dif else 'equal','still different without a-2:',two(s,True)[0]!=two(h,True)[0])
    if diagnose:
        witness=None;bad=0;affected=0
        for s in sources:
            Z,_,_=two(s);W,err,ex=two(s,True);assert sum(Z.values())==sum(W.values()) and (Z!=W)==bool(err)
            bad+=err;affected+=bool(err)
            if not witness and ex:witness=ex
        print('ablate original grade a-2: affected representatives, false stays (one per representative, no orbit reweighting), first witness:',affected,bad,witness,flush=True)

if __name__=='__main__':trial(8,True)
