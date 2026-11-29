"""Root decomposition of (3,4); count all labeled assignments with one FIXED
root. No eight-site parents or global Ramsey threshold as inputs. B has no
uniform triple, so has <=5 sites by the elementary six-site argument."""
from itertools import combinations,product
from collections import Counter
from math import comb

def cores(b):
 P=list(combinations(range(b),2))
 for g in range(1<<len(P)):
    E={p for i,p in enumerate(P) if g>>i&1}
    if all(0<sum(p in E for p in combinations(t,2))<3 for t in combinations(range(b),3)):yield E

def count(n):
 ans=Counter()
 for a in range(4):
    b=n-1-a
    if b>5:continue
    V=range(b);full=(1<<b)-1
    for E in cores(b):
        edges=[(1<<x)|(1<<y) for x,y in E];non=[(1<<x)|(1<<y) for x,y in combinations(V,2) if (x,y) not in E];rows=[m for m in range(full+1) if not any(m&e==e for e in edges)]
        pairs={(s,t) for s,t in product(rows,repeat=2) if all((s|t)&p for p in non)}
        ok=sum(all((s,t) in pairs for s,t in combinations(R,2)) and all((s|t|u)==full for s,t,u in combinations(R,3)) for R in product(rows,repeat=a));ans[a]+=comb(n-1,a)*ok
 return ans
if __name__=='__main__':
 for n in (8,9):print(n,count(n))
 E={(i,(i+1)%5) for i in range(5)};E={tuple(sorted(t)) for t in E};R=[s for s in range(32) if all(not(s>>x & s>>y &1) for x,y in E)];N=[(1<<x)|(1<<y) for x,y in combinations(range(5),2) if (x,y) not in E];ok=lambda s,t:all((s|t)&p for p in N);print('C5 row count',len(R),'degrees',Counter(sum(ok(s,t) for t in R) for s in R));assert not any(ok(s,s) for s in R) and not any(ok(s,t) and ok(t,u) and ok(s,u) for s,t,u in combinations(R,3))
