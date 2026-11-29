"""Select a separating inequality from a fixed library, or return an explicit
mixture passing the whole library. Local inputs: stored (n-1)-site catalogues.
The library uses only n; no known threshold in the test expressions."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path
from ramsey_r36_root_fractional import simplex
DIR=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues'

def features(line):
 h=ord(line[0])-63;bs=''.join(f'{ord(c)-63:06b}' for c in line[1:]);d=[0]*h
 for j in range(h):
    for i in range(j):
        if bs[j*(j-1)//2+i]=='1':d[i]+=1;d[j]+=1
 e=sum(d)//2;w=sum(comb(v,2) for v in d);return h,e,w

def library(h,e,w):
 n=h+1;m=comb(n,2);p=F(e,comb(h,2));q=F(w,3*comb(h,3));r=F(comb(e,2)-w,3*comb(h,4));z={}
 for label,limit,mean,fac in [('degree',n-1,(n-1)*p,(n-1)*(n-2)*q),('edges',m,m*p,6*comb(n,3)*q+6*comb(n,4)*r)]:
    for a in range(limit):z[label,a]=fac-2*a*mean+a*(a+1)
 z['contrast',0]=2*(n-2)*(p+(n-4)*q-(n-3)*r)
 return z

def certify(profiles):
 Z=[library(*p) for p in profiles];tags=[t for t in Z[0] if min(z[t] for z in Z)<0];A=[[z[t] for z in Z] for t in tags];cols=len(Z)
 for i,row in enumerate(A):
    if max(row)<0:return 'cut',[(tags[i],1)],max(row)
 # Prefer simple integer certificates; then solve the finite separation problem.
 for i,j in combinations(range(len(A)),2):
    for b in range(1,17):
        for c in range(1,17):
            hi=max(b*u+c*v for u,v in zip(A[i],A[j]));
            if hi<0:return 'cut',[(tags[i],b),(tags[j],c)],hi
 for j,z in enumerate(Z):
    if all(v>=0 for v in z.values()):return 'mixture',[(profiles[j],F(1))],None
 K=max(max(row) for row in A)+1;M=[[K-v for v in row] for row in A];x,y=simplex(M,[1]*len(M));x=[F(a).limit_denominator(10**7) for a in x];y=[F(a).limit_denominator(10**7) for a in y]
 if sum(x)>0 and min(x)>=0 and all(sum(w*v for w,v in zip(x,row))>=0 for row in A):return 'mixture',[(p,v/sum(x)) for p,v in zip(profiles,x) if v],None
 hi=max(sum(v*row[j] for row,v in zip(A,y)) for j in range(cols));assert min(y)>=0 and hi<0;return 'cut',[(p,v) for p,v in zip(tags,y) if v],hi
if __name__=='__main__':
 for path in sorted(DIR.glob('*.g6')):
    profiles=sorted(set(map(features,path.read_text().splitlines())));print(path.name,len(profiles),certify(profiles),flush=True)
