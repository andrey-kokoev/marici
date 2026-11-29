"""S7 quotient test by full restriction to S3 x S4. Integer character computations."""
from itertools import permutations,product,combinations
from functools import lru_cache
from collections import Counter
from math import factorial,prod

def parts(n,m=99):
 if not n:yield ();return
 for h in range(min(m,n),0,-1):
    for t in parts(n-h,h):yield (h,)+t

def size(t):return factorial(sum(t))//prod(k**v*factorial(v) for k,v in Counter(t).items())
@lru_cache(None)
def chi(lam,mu):
 # Frobenius coefficient of x^(lambda+delta) in Vandermonde * product of power sums.
 n=len(lam);target=tuple(a+n-1-i for i,a in enumerate(lam));D={}
 for p in permutations(range(n)):
    x=tuple(n-1-i for i in p)
    if all(v<=t for v,t in zip(x,target)):D[x]=(-1)**sum(a>b for a,b in combinations(p,2))
 for k in mu:
    T=Counter()
    for x,c in D.items():
     for i in range(n):
        if x[i]+k<=target[i]:T[x[:i]+(x[i]+k,)+x[i+1:]]+=c
    D=T
 return D.get(target,0)
def perm(mu):
 p=[]
 for r in mu:
    i=len(p);p.extend([*range(i+1,i+r),i])
 return p

def trace(mu,selected):
 p=perm(mu);V=range(7);edges=list(combinations(V,2));fixed=lambda e:set(e)=={p[i] for i in e}
 if selected:
    return sum((sum(p[k]==k for k in V if k not in e) if (e[0]<3)!=(e[1]<3) else 1) for e in edges if fixed(e))
 z=sum(map(fixed,edges))-1
 for t in combinations(V,3):
    if fixed(t):z+=sum(fixed(e) for e in combinations(t,2))-1
 return z

def run():
 P=list(parts(7));H=list(product(parts(3),parts(4)));N=factorial(3)*factorial(4);dims=[chi(i,(1,)*7) for i in P];mult=[sum(size(j)*chi(i,j)*trace(j,False) for j in P)//factorial(7) for i in P];assert sum(d*m for d,m in zip(dims,mult))==90
 def restrict(f):return [sum(size(x)*size(y)*chi(a,x)*chi(b,y)*f(x,y) for x,y in H)//N for a,b in H]
 W=restrict(lambda x,y:trace(x+y,True));R=[restrict(lambda x,y,i=i:chi(i,tuple(sorted(x+y,reverse=True)))) for i in P];sol=[]
 for q in product(*(range(m+1) for m in mult)):
    if all(sum(v*r[j] for v,r in zip(q,R))>=w for j,w in enumerate(W)):
        sol.append((sum(v*d for v,d in zip(q,dims)),[(p,v) for p,v in zip(P,q) if v]))
 print('source',[(p,m,d) for p,m,d in zip(P,mult,dims) if m]);print('admissible',len(sol),'min',min(v for v,_ in sol));print(sorted(sol)[:4]);assert len(sol)==1 and sol[0][0]==90
 for j,h in enumerate(H):
    source=sum(m*r[j] for m,r in zip(mult,R));hits=[(i,r[j]) for i,m,r in zip(P,mult,R) if m and source-r[j]<W[j]]
    if hits:print(h,'required',W[j],'source',source,'removal ruled out',hits)
if __name__=='__main__':run()
