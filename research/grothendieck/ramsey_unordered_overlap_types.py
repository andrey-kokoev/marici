"""Order-free inclusion-exclusion by isomorphism type of a compatible family
of bad demands on its occupied sites. Tiny exact oracle; not a fast type generator."""
from itertools import combinations,permutations
from math import comb,factorial,perm

def types(m,j,k):
    P=list(combinations(range(m),2));D=[(c,t) for c,r in enumerate((j,k)) for t in combinations(range(m),r)];site=[sum(1<<i for i in t) for _,t in D];edges=[sum(1<<i for i,p in enumerate(P) if set(p)<=set(t)) for _,t in D];idx={d:i for i,d in enumerate(D)}
    actions=[[1<<idx[c,tuple(sorted(pi[x] for x in t))] for c,t in D] for pi in permutations(range(m))];seen=set();result=[]
    for family in range(1<<len(D)):
        if family in seen:continue
        ids=[i for i in range(len(D)) if family>>i&1];used=0;fixed=[0,0]
        for i in ids:used|=site[i];fixed[D[i][0]]|=edges[i]
        if used!=(1<<m)-1 or fixed[0]&fixed[1]:continue
        orbit={sum(a[i] for i in ids) for a in actions};seen.update(orbit);aut=factorial(m)//len(orbit)
        result.append((m,aut,(-1)**len(ids),(fixed[0]|fixed[1]).bit_count()))
    return result

def avoid(n,types):
    return sum(sign*(perm(n,m)//aut)*(1<<(comb(n,2)-p)) for m,aut,sign,p in types if m<=n)
if __name__=='__main__':
    alltypes=[]
    for n in range(6):
        new=types(n,3,4);alltypes.extend(new);ans=avoid(n,alltypes)
        P=list(combinations(range(n),2));demands=[(c,sum(1<<i for i,p in enumerate(P) if set(p)<=set(t))) for c,r in [(0,3),(1,4)] for t in combinations(range(n),r)]
        direct=sum(all((x&mask)!=mask if c==0 else bool(x&mask) for c,mask in demands) for x in range(1<<len(P)));assert direct==ans
        print(n,'new types',len(new),'cumulative types',len(alltypes),'avoid',ans)
