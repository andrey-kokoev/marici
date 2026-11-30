"""Test a direct affine sign readout of jm on the unpacked Cl(5,0) product.
Discovery: uv run --with scipy --with sympy python <file> find
Replay rational convex certificate: python <file>. All controls relabel the
same legal core; every negative lacks jm. No catalog completeness needed."""
from itertools import combinations
from pathlib import Path
from random import Random
from fractions import Fraction as Q
import sys,json
ROOT=Path(__file__).resolve().parents[1];OUT=Path(__file__).with_suffix('.json');I=range(17);P=list(combinations(I,2))
s=(ROOT/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6').read_text().splitlines()[0];bits=''.join(f'{ord(c)-63:06b}' for c in s[1:]);E={(i,j) for i,j in P if bits[j*(j-1)//2+i]=='1'};assert all(any(p not in E for p in combinations(t,2)) for t in combinations(I,3)) and all(any(p in E for p in combinations(t,2)) for t in combinations(I,6));even=[m for m in range(32) if m.bit_count()%2==0];odd=[m^1 for m in even]
sign=[[(-1)**sum((j% (1<<h)).bit_count() for h in range(5) if i>>h&1) for j in range(32)] for i in range(32)]
def calc(p):
 assert sorted(p)==list(I);u=[0]*16;v=u.copy();n=u.copy();r=u.copy();G={(min(p[i],p[j]),max(p[i],p[j])) for i,j in E}
 for i,j in G:
    d=j-i;u[i]+=d;v[16-j]+=d;n[d-1]+=1;r[d-1]+=i+1
 a=[0]*32;b=a.copy();z=a.copy()
 for i,(e,o) in enumerate(zip(even,odd)):
    a[e]=u[i]+v[i];a[o]=u[i]-v[i];b[e]=n[i];b[o]=2*r[i]-(17-i)*n[i]
 for i,x in enumerate(a):
    for j,y in enumerate(b):z[i^j]+=sign[i][j]*x*y
 return z,(9,12) in G,(u[9],r[1])
target,plus,readings=calc(list(I));assert plus and readings==(3,8)
if sys.argv[1:]==['find']:
 import numpy as np, sympy as sp
 from scipy.optimize import linprog
 rng=Random(4362);samples=[];zs=[]
 for _ in range(600):
    p=list(I)
    if _%4==0:rng.shuffle(p)
    else:
        i=rng.choice([9,12]);j=rng.choice(list(I));p[i],p[j]=p[j],p[i]
        for h in range(rng.randrange(8)):
            i,j=rng.sample(list(I),2);p[i],p[j]=p[j],p[i]
    z,hit,_=calc(p)
    if not hit:samples.append(p);zs.append(z)
 # Adversarial controls: use candidate separating hyperplanes to find negative
 # examples on the wrong side. Batch neighboring label swaps for speed.
 adj=np.array([[int(tuple(sorted((i,j))) in E) for j in I] for i in I]);ii,jj=np.array(P).T
 F=np.zeros((len(P),32));G=F.copy();perm=np.array([list(I) for edge in P]);
 for h,(i,j) in enumerate(P):
    d=j-i;F[h,even[i]]+=d;F[h,odd[i]]+=d;F[h,even[16-j]]+=d;F[h,odd[16-j]]-=d;G[h,even[d-1]]=1;G[h,odd[d-1]]=2*(i+1)-(18-d);perm[h,i],perm[h,j]=j,i
 for roundno in range(200):
        A=np.array([[1]+z for z in zs],dtype=float).T;t=np.array([1]+target);sol=linprog(np.zeros(len(zs)),A_eq=A,b_eq=t,bounds=(0,None),method='highs')
        if sol.success:
            J=np.flatnonzero(sol.x>1e-9);M=sp.Matrix([[1]+zs[j] for j in J]).T;weights=M.gauss_jordan_solve(sp.Matrix(list(map(int,t))))[0];assert all(w>0 for w in weights);OUT.write_text(json.dumps([{'permutation':samples[j],'weight':str(w)} for j,w in zip(J,weights)],indent=1)+'\n');break
        diff=A[1:].T-t[1:];sep=linprog([0]*32+[-1],A_ub=np.column_stack((diff,np.ones(len(zs)))),b_ub=np.zeros(len(zs)),bounds=[(-1,1)]*32+[(0,None)],method='highs');w=sep.x[:32];mat=np.array(sign)*w[np.bitwise_xor.outer(np.arange(32),np.arange(32))];top=np.argsort(diff@w)[-6:]
        for start in top:
            v=np.argsort(samples[start]);last=-np.inf
            for step in range(35):
                batch=v[perm];X=adj[batch[:,ii],batch[:,jj]];scores=np.sum(((X@F)@mat)*(X@G),axis=1);scores[adj[batch[:,9],batch[:,12]]!=0]=-np.inf;k=np.argmax(scores)
                if scores[k]<=last+1e-6:break
                last=scores[k];v=batch[k]
            p=np.argsort(v).tolist();z,hit,_=calc(p);assert not hit;samples.append(p);zs.append(z)
 else:raise SystemExit('no hull witness')
cert=json.loads(OUT.read_text());pts=[]
for row in cert:
 z,hit,_=calc(row['permutation']);w=Q(row['weight']);assert not hit and w>0;pts.append((w,z))
assert sum(w for w,z in pts)==1 and all(sum(w*z[k] for w,z in pts)==v for k,v in enumerate(target));print('verified',len(pts),'positive weights; named-positive product equals convex average of named-negative products')
