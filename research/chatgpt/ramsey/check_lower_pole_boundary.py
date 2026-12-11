"""Exclude empty-row multiplicities by partial seed-row tests; do not choose internal links."""
from itertools import combinations,combinations_with_replacement
from collections import Counter


def pole_counts(g):
    V=tuple(sorted(g));k=4;S=set(V);N=tuple(range(len(V),len(V)+3));allv=V+N
    e=lambda i,j:tuple(sorted((i,j)));cq=lambda q:set(combinations(sorted(q),2))
    rows=[set(r) for j in range(6) for r in combinations(V,j) if not any(b in g[a] for a,b in combinations(r,2)) and not any(all(b not in g[a] for a,b in combinations(t,2)) for t in combinations(S-set(r),3))]
    output=Counter()
    for rs in combinations_with_replacement(rows,3):
        D={e(i,j):j in g[i] for i,j in combinations(V,2)};D.update({e(i,v):i in r for v,r in zip(N,rs) for i in V});ok=True
        for i,j in combinations(N,2):
            A=rs[N.index(i)];B=rs[N.index(j)];no=bool(A&B);yes=any(b not in g[a] for a,b in combinations(S-A-B,2))
            if yes and no:ok=False;break
            if yes or no:D[e(i,j)]=yes
        if not ok:continue
        # Each new first edge needs a possible second-four witness if it is removed.
        # Unknown links may be second in a witness; consistency between witnesses is not assumed.
        if any(not any(all(D.get(f)!=True for f in cq((*p,*q))-{p}) for q in combinations(set(allv)-set(p),2)) for p,val in D.items() if val and set(p)&set(N)):continue
        # Each point has first degree 2..3 at order eight.
        if any(sum(D.get(e(i,j))==True for j in allv if j!=i)>3 or sum(D.get(e(i,j))!=False for j in allv if j!=i)<2 for i in allv):continue
        output[sum(not r for r in rs)]+=1
    return output

if __name__=='__main__':print(pole_counts({i:{(i-1)%5,(i+1)%5} for i in range(5)}))
