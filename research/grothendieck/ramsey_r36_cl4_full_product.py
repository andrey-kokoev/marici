"""Pilot full Cl(4,0) with 16 coefficient slots, not 16 generating vectors.
Binary mask order is a convention. Independent audit by 16x16 left action
on the exterior basis (wedge plus contraction for each unit generator)."""
from pathlib import Path

def mul(a,b):
 z=[0]*16
 for p,x in enumerate(a):
  for q,y in enumerate(b):
   swaps=sum((q&((1<<i)-1)).bit_count() for i in range(4) if p>>i&1)
   z[p^q]+=(-1)**swaps*x*y
 return z

def left_gen(i,x):
 z=[0]*16
 for q,v in enumerate(x):z[q^(1<<i)]=(-1)**((q% (1<<i)).bit_count())*v
 return z

def audit(a,b):
 z=[0]*16
 for p,c in enumerate(a):
  x=b
  for i in reversed(range(4)):
   if p>>i&1:x=left_gen(i,x)
  z=[v+c*w for v,w in zip(z,x)]
 assert z==mul(a,b);return z
if __name__=='__main__':
 src=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6';seen=set()
 for k,s in enumerate(src.read_text().splitlines()):
  bits=''.join(f'{ord(c)-63:06b}' for c in s[1:]);e=[(i,j) for j in range(1,17) for i in range(j) if bits[j*(j-1)//2+i]=='1'];a=[sum(j-i for i,j in e if i==t) for t in range(16)];b=[sum(i+1 for i,j in e if j-i==d) for d in range(1,17)];p=audit(a,b);seen.add(tuple(p));
  if k==0:print('P',p,'slot 8',p[8],'named term',a[9]*b[1]);print('grades',[[x for m,x in enumerate(p) if m.bit_count()==g] for g in range(5)])
 print('distinct products on 7 records',len(seen))
