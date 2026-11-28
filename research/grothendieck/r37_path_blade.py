"""Compute the unmarked-port veto in exterior dimension six, without independent-set counts or child data. Bit-mask basis, exact integer coefficients."""
from itertools import combinations
from collections import Counter

def wedge(x,y):
    out={}
    for a,u in x.items():
        for b,v in y.items():
            if a&b:continue
            inv=sum((b&((1<<i)-1)).bit_count() for i in range(6) if a>>i&1)
            k=a|b;out[k]=out.get(k,0)+(-1)**inv*u*v
    return {k:v for k,v in out.items() if v}

def table(coords):
    X=[{1<<j:t**j for j in range(6)} for t in coords];B=[wedge(a,b) for a,b in zip(X,X[1:])];out=[]
    for mask in range(1<<len(B)):
        total={}
        for i,b in enumerate(B):
            if mask>>i&1:
                for k,v in b.items():total[k]=total.get(k,0)+v
        out.append(wedge(wedge(total,total),total).get(63,0))
    return out

def score(c,g,m,S,P,cubes):
    U=sorted(set(range(len(S)))-set(m))
    if any(c>>P.index(e)&1 for e in combinations(U,2)):return 0
    blocked={g-1,g}.union(*(S[i] for i in U));free=sum(1<<i for i in range(9) if i not in blocked)
    return cubes[free]

if __name__=='__main__':
    T=table(range(10));alt=table([i*i for i in range(10)]);reverse=lambda m:int(f'{m:09b}'[::-1],2)
    for m in range(512):
        expect=any(b-a>1 and c-b>1 for a,b,c in combinations([i for i in range(9) if m>>i&1],3));assert (T[m]>0)==expect==(alt[m]>0)==(T[reverse(m)]>0)
    from r37_unmarked_path_gate import S,P,parents,gate,verdict
    C=Counter()
    for c in parents:
        for g in range(1,9):
            for m in P:
                reject=score(c,g,m,S,P,T)>0;assert reject==gate(c,g,m)[0]
                if c not in (224,352):C[reject,verdict(c,g,m)]+=1
    print('512 masks verified; controls',[(f,score(*f,(3,4),S,P,T)) for f in ((352,4),(224,1))], 'other parents',C)
