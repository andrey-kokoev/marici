"""Exact grade-one Clifford products and product-only factor readback on seven named cores.
No original factor, reference graph, or legal graph catalogue given to the decoder.
Constraints are necessary integer bounds and a shared first moment, not completeness tests
for Ramsey legality. A singleton is sufficient, multiple candidates inconclusive."""
from itertools import combinations
from pathlib import Path
from collections import Counter
N=16;I=range(N);P=list(combinations(I,2)); perm=[(i//3*3+(i+1)%3) if i<15 else 15 for i in I]
def frame(r,m):
 if m==1:return [sum(r[:N-i]) for i in I]
 if m==2:return [sum(r[i:]) for i in I]
 return [r[perm.index(i)] for i in I]
def inverse(t,m):
 u=[a-b for a,b in zip(t,t[1:]+[0])];return u[::-1] if m==1 else u if m==2 else [t[i] for i in perm]
def lower(x,m):return [2*a-(x[i-1] if i else 0)-(x[i+1] if i+1<N else 0) for i,a in enumerate(x)] if m==2 else x
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def gp(l,r,m):
 t=frame(r,m);return dot(lower(l,m),t),[[l[i]*t[j]-t[i]*l[j] for j in I] for i in I]
bounds=[(N-i)*(N-i+1)//2 for i in I]
def decode(s,w,m):
 # W_ij l_k = W_kj l_i + W_ik l_j for any factor in the product plane.
 i,j=min(((i,j) for i,j in P if w[i][j]),key=lambda p:(bounds[p[0]]+1)*(bounds[p[1]]+1));D=w[i][j]
 for a in range(bounds[i]+1):
  for b in range(bounds[j]+1):
   if not(a or b):continue
   z=[w[k][j]*a+w[i][k]*b for k in I];
   if any(v%D for v in z):continue
   l=[v//D for v in z];
   if any(not 0<=v<=B for v,B in zip(l,bounds)):continue
   u=lower(l,m);h=dot(l,u);nums=[s*l[k]+sum(u[v]*w[v][k] for v in I) for k in I];
   if any(v%h for v in nums):continue
   r=inverse([v//h for v in nums],m)
   if any(not 0<=v<=B for v,B in zip(r,bounds)) or sum((i+1)*(l[i]-r[i]) for i in I):continue
   assert gp(l,r,m)==(s,w);yield l,r
if __name__=='__main__':
 path=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6'
 for m in (1,2,3):
  counts=[]
  for k,line in enumerate(path.read_text().splitlines()):
   b=''.join(f'{ord(c)-63:06b}' for c in line[1:]);edges=[(i,j) for j in range(1,N+1) for i in range(j) if b[j*(j-1)//2+i]=='1'];l=[sum(y-x for x,y in edges if x==i) for i in I];r=[sum(x+1 for x,y in edges if y-x==d) for d in range(1,N+1)];s,w=gp(l,r,m);cand=list(decode(s,w,m));assert (l,r) in cand;counts.append(len(cand));
   if k==0:print('model',m,'scalar',s,'nonzero bivector slots',sum(bool(w[i][j]) for i,j in P),'decoded (L_j,R_2)',[(x[9],y[1]) for x,y in cand]);assert (l[9],r[1])==(3,8)
  print('factor candidates across seven cores',counts)
