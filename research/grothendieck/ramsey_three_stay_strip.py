"""Exact joint stay-position law for a fixed three-cover template. Vertices are
sampled in uniform order; grouped deletion by last vertex avoids shape catalogues.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb, factorial
from ramsey_word_last_arrow import determinant


def orders(c,edges=()):
    # centers are always indexed 0,1,2; mask retains centers still present.
    @lru_cache(None)
    def rec(mask,cs):
        n=mask.bit_count()+sum(cs)
        if not n:return 0,{'':1}
        # In any independent set, choose its centers and take all compatible outside labels.
        a=max(t.bit_count()+sum(v for j,v in enumerate(cs) if not t&j) for t in range(8) if not t&~mask and not any(t&b==b for b in edges))
        out=Counter()
        def add(next_state,w):
            aa,words=rec(*next_state);suffix='I' if a>aa else 'S'
            for u,z in words.items():out[u+suffix]+=w*z
        for i in range(3):
            if mask>>i&1:add((mask^(1<<i),cs),1)
        for i,v in enumerate(cs):
            if v:
                d=list(cs);d[i]-=1;add((mask,tuple(d)),v)
        return a,out
    a,out=rec(7,tuple(c));rec.cache_clear();return a,out


def nested(d,b,c,pad=0):
    ct=[0]*8;ct[0]=pad;ct[1]=d-b;ct[3]=b-c;ct[7]=c;return ct


def five_cycle(n):
    # Centers at cycle positions 0,2,4. Other two vertices meet consecutive pairs.
    ct=[0]*8;ct[0]=n-5;ct[3]=ct[6]=1;return ct,(5,)


def critical(n):
    d=n-3
    for b in range(2,d+1):
        for c in range(1,b+1):
            if (b,c)==(d,1 if d==3 else d-1):continue
            yield nested(d,b,c),()
    if n==6:yield [0,1,0,0,0,1,1,0],(3,)
    else:yield [0,d-2,1,0,0,0,1,0],()


@lru_cache(None)
def projected(w):
    # Subsequence DP for signed movement of I letters; no subset enumeration.
    h={'':1}
    for c in w:
        q=Counter()
        for v,t in h.items():
            q[v+c]+=t
            if c=='I':q[v]-=t
        h=q
    out=Counter()
    for v,t in h.items():out[v+'I'*(len(w)-len(v))]+=t
    return {v:t for v,t in out.items() if t}


def check(n,p=1009):
    tests=[projected(''.join('S' if k in (i,j,n) else 'I' for k in range(1,n+1))) for i,j in combinations(range(2,n),2) if (i,j)!=(2,3)]
    H=[]
    for ct,E in critical(n):
        a,row=orders(ct,E);assert a==n-3 and sum(row.values())==factorial(n)
        H.append([sum(t*row.get(v,0) for v,t in f.items()) for f in tests]);assert row['IISSS'+'I'*(n-5)]==row['ISISS'+'I'*(n-5)]
    assert len(H)==len(tests)==comb(n-2,2)-1
    return determinant(H,p)


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--through',type=int,default=12);args=ap.parse_args()
    _,base=orders(*five_cycle(5));assert base=={'IISSS':60,'ISISS':60}
    for n in range(6,args.through+1):
        d=check(n);print(n,comb(n-2,2)-1,d,flush=True);assert d

