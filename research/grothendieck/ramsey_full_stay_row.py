"""One-stay row at arbitrary r>=2. Count pure prefixes inside qualifying finishes.
For nonempty edge shapes sum over subsets of prefix labels by slot role, then
restore labeled shapes and divide by the number of prefix subsets.
"""
from collections import Counter
from functools import lru_cache
from math import comb
from ramsey_near_stay_transfer import transfer
from ramsey_star_center_delta import families,PARENTS


def C(n,k):return comb(n,k) if 0<=k<=n else 0


def row(I,M,N,r):
    I=sorted(I); M=sorted(M); full=(1<<len(M))-1
    H={s:sum(1<<i for i,m in enumerate(M) if s&m) for s in I}; types=Counter(H.values())
    # Edgeless with a top witness: final minimum hit count exactly one.
    states={(0,0,0):1}; peak=0
    for t in range(1,r+1):
        nxt=Counter()
        for (seen,rep,pos),v in states.items():
            for h,k in types.items():
                u=seen|h;nxt[u,rep|(seen&h),pos or (t if u==full else 0)]+=v*k
        states=nxt;peak=max(peak,len(states))
    out={'empty/top':tuple(sum(v for (u,b,j),v in states.items() if j==p and b!=full) for p in range(1,r+1))}
    residual,stats=transfer(I,M,N,r);out['empty/near']=residual[r]
    D=[sum(1<<i for i,s in enumerate(I) if not s&m) for m in M]; U=(1<<len(I))-1
    @lru_cache(None)
    def ie(mask):
        c=Counter()
        for i,d in enumerate(D):
            if not mask>>i&1:continue
            diff=Counter({d:1})
            for v,w in c.items():diff[v&d]-=w
            c.update(diff);c=Counter({v:w for v,w in c.items() if w})
        return tuple(c.items())
    def put(key,acc):
        pre=[]
        for j,v in enumerate(acc):
            q,b=divmod(v,C(r,j));assert not b;pre.append(q)
        assert pre[-1]==0
        out[key]=tuple(a-b for a,b in zip(pre,pre[1:]))
    # An endpoint pair qualifies when the isolates share a witness with at
    # least one endpoint. A prefix containing one endpoint must pass its own test.
    ep=Counter(tuple(sorted((full^H[x],full^H[y]))) for x in I for y in I if not x&y and (H[x]&H[y])!=full)
    acc=[0]*(r+1); n=r-2
    for (x,y),mult in ep.items():
        for d,w in ie(x|y):
            a=d.bit_count();k=C(r,2)*mult*w
            for j in range(r):
                acc[j]+=k*C(n,j)*a**n
                if 1<=j<=n+1:
                    acc[j]+=k*C(n,j-1)*a**(n-j+1)*sum(v*(d&f).bit_count()**(j-1) for h in (x,y) for f,v in ie(h))
    put('edge',acc)
    # A pure prefix without the center needs no extra test. With the center,
    # it can contain only isolates, all sharing an old maximum with the center.
    acc=[0]*(r+1)
    for x in I:
        safe=sum(1<<i for i,t in enumerate(I) if not t&x)
        for d,w in ie(full):
            a=d.bit_count();b=(d&safe).bit_count()
            for leaves in range(2,r):
                n=r-1-leaves;k=r*C(r-1,leaves)*w*b**leaves
                for j in range(r):
                    acc[j]+=k*C(r-1,j)*a**n
                    if 1<=j<=n+1:
                        acc[j]+=k*C(n,j-1)*a**(n-j+1)*sum(v*(d&f).bit_count()**(j-1) for f,v in ie(full^H[x]))
    put('star',acc)
    return out,(len(types),peak,*stats,len(ep),ie.cache_info().currsize)

if __name__=='__main__':
    for name,g,s,k in zip('AB',PARENTS,(9,17),(32,8)):
        for arms in ((2,k,2|k),(0,2|k,2|k)):
            h,I,M,_=families(g,s,arms);N=[x for x in I if x.bit_count()==max(map(int.bit_count,M))-1]
            for r in (3,4,5):
                result,stats=row(I,M,N,r);tot=tuple(map(sum,zip(*result.values())))
                if r==3:assert tot=={('A',256):(1884509,1654348,1437917),('A',260):(1837600,1672861,1453541),('B',256):(1842693,1621132,1399147),('B',260):(1768996,1632101,1414453)}[name,len(I)]
                print(name,len(I),r,result,'TOTAL',tot,'STATS',stats,flush=True)
