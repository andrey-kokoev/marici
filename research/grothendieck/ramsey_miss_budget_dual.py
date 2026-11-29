"""Exact fractional miss-budget bound and dual certificate. Compare primal
row multiplicities and nonnegative dual weights independently of the pivot path."""
from fractions import Fraction as Q
from ramsey_r35_root_contacts import cores

def audit(g,k):
 I=sorted((s for s in range(1<<len(g)) if all(not(g[i]&s) for i in range(len(g)) if s>>i&1)),key=lambda s:-s.bit_count());M=[c for c in I if not any(c!=s and c&s==c for s in I)]
 A=[[int(not c&s) for c in M] for s in I];b=[k-1-s.bit_count() for s in I];m=len(I);n=len(M);basic=list(range(n,n+m));T=[list(map(Q,row+[int(i==j) for j in range(m)]+[b[i]])) for i,row in enumerate(A)]+[list(map(Q,[-1]*n+[0]*(m+1)))]
 while any(t<0 for t in T[-1][:-1]):
    e=next(i for i,v in enumerate(T[-1][:-1]) if v<0);_,_,l=min((row[-1]/row[e],basic[i],i) for i,row in enumerate(T[:-1]) if row[e]>0);basic[l]=e
    p=T[l][e];T[l]=[v/p for v in T[l]]
    for i,row in enumerate(T):
        if i!=l and row[e]:T[i]=[v-row[e]*w for v,w in zip(row,T[l])]
 x=[Q(0)]*n
 for i,j in enumerate(basic):
    if j<n:x[j]=T[i][-1]
 y=T[-1][n:n+m];value=sum(x);assert min(x+y)>=0 and all(sum(v*t for v,t in zip(row,x))<=h for row,h in zip(A,b)) and all(sum(y[i]*A[i][j] for i in range(m))>=1 for j in range(n)) and value==sum(v*h for v,h in zip(y,b))
 return value,[(s,str(v)) for s,v in zip(M,x) if v],[(s,str(v)) for s,v in zip(I,y) if v]
if __name__=='__main__':
 for code,g in sorted(cores().items()):print(code,*audit(g,5))
