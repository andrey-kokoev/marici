"""Core-independent rule: for target d, give each maximal contact row d units
of demand. Repeatedly select ALL unlinked sets with largest number of underpaid
rows missed per unit of budget; increment their integer weights. Ties handled
simultaneously, so no site order or orbit labels enter. Return only an exactly
checked certificate. Failure of this greedy rule is not a feasibility proof."""
from ramsey_r36_root_fractional import parents,key,extensions
from collections import Counter

def rule(g,k,goal,limit):
 n=len(g);I=[s for s in range(1,1<<n) if all(not(g[i]&s) for i in range(n) if s>>i&1)];M=[r for r in I if not any(r!=s and r&s==r for s in I)];H=[sum(1<<i for i,r in enumerate(M) if not r&s) for s in I];b=[k-1-s.bit_count() for s in I]
 for d in range(1,limit+1):
    scores=[0]*len(M);y=Counter();cost=0
    while cost<goal*d:
        under=sum(1<<i for i,t in enumerate(scores) if t<d)
        if not under:
            assert cost==sum(b[j]*v for j,v in y.items()) and all(sum(v for j,v in y.items() if not I[j]&r)>=d for r in M)
            return d,cost,min(scores),len(y)
        best,den=0,1;ties=[]
        for j,h in enumerate(H):
            num=(under&h).bit_count();a=num*den;c=best*b[j]
            if a>c:best,den,ties=num,b[j],[j]
            elif a==c:ties.append(j)
        if not best:break
        for j in ties:
            y[j]+=1;cost+=b[j]
            for i in range(len(M)):scores[i]+=H[j]>>i&1
 return None

def levels():
 ls=[{0:()}]
 for _ in range(8):
    d={}
    for g in ls[-1].values():
        for t in extensions(g):d.setdefault(key(t),t)
    ls.append(d)
 return ls
if __name__=='__main__':
 ls=levels()
 for n in [12,13]:
    for i,g in enumerate(parents(n,ls)):print(n,i,rule(g,6,17-n,100),flush=True)
