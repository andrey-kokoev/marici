"""Check sizing and product equivariance for pinned comparisons. Fixtures at
both sizes are algebra controls, not claimed legal Ramsey fillings."""
import json
from pathlib import Path
from random import Random
from collections import Counter
C=json.loads(Path(__file__).with_suffix('.json').read_text())
def channels(m,E):
 n=m-1;L=[0]*n;V=[0]*n;R=[0]*n;N=[0]*n
 for i,j in E:
    d=j-i;L[i]+=d;V[n-j]+=d;R[d-1]+=i+1;N[d-1]+=1
 return (([a+b for a,b in zip(L,V)],[a-b for a,b in zip(L,V)]),(N,[2*z-(m+1-d)*v for d,(z,v) in enumerate(zip(R,N),1)]))
def pack(ch,n,B):
 v=[0]*(1<<n)
 for h,array in enumerate(ch):
    slots=[a for a in range(1<<n) if a.bit_count()%2==h];k=len(slots)
    for i,x in enumerate(array):v[slots[i%k]]+=x*B**(i//k)
    for j in range(min(k,len(array))):
        a=v[slots[j]]
        for x in array[j::k]:
            y=(a+B//2)%B-B//2;assert y==x;a=(a-y)//B
        assert not a
 return v
def flip(a):return [v*(-1)**i.bit_count() for i,v in enumerate(a)]
def gp(a,b,p,q):
 r=p+q;z=[0]*(1<<r);neg=((1<<q)-1)<<p
 for i,x in enumerate(a):
    for j,y in enumerate(b):
        parity=(i&j&neg).bit_count()+sum((j% (1<<h)).bit_count() for h in range(r) if i>>h&1);z[i^j]+=(-1)**parity*x*y
 return z
for t in C['targets']:
 m=t['known_threshold']-1;n=m-1;cases=Counter();rng=Random(4362);E={(i,j) for j in range(m) for i in range(j) if rng.randrange(2)};F={(m-1-j,m-1-i) for i,j in E};B=8*m*m+1
 for p,q in C['signatures']:
    rank=p+q;a,b=[pack(c,rank,B) for c in channels(m,E)];ar,br=[pack(c,rank,B) for c in channels(m,F)];assert (ar,br)==(flip(a),flip(b));assert gp(ar,br,p,q)==flip(gp(a,b,p,q));slots=1<<(rank-1);cases[(rank,(n+slots-1)//slots)]+=1
 print(t['jk'],'readings per parity',n,'(rank,max readings per blade): signatures',dict(cases),'root slots',m,'capacity',sum(t['root_caps']))
