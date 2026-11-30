"""Full Cl(4,0), integer coefficient packing. No graph input in decode or
involution. Bounds: each L or mirrored incoming sum <= 136, each |M| <=
2*136+17*16=544. Radix 2049 is odd and symmetric remainder is unique."""
from pathlib import Path
from ramsey_r36_cl4_full_product import audit
B=2049
EV=[m for m in range(16) if m.bit_count()%2==0];OD=[m^1 for m in EV]
def pack(e,o):
    z=[0]*16
    for slots,v in ((EV,e),(OD,o)):
        assert all(abs(t)<=B//2 for t in v)
        for i,m in enumerate(slots):z[m]=v[i]+B*v[i+8]
    return z

def unpack(z,slots):
    low=[(z[m]+B//2)%B-B//2 for m in slots];return low+[(z[m]-l)//B for m,l in zip(slots,low)]

def flip(z):return [v*(-1)**m.bit_count() for m,v in enumerate(z)]

def encode(edges):
    u=[sum(b-a for a,b in edges if a==i) for i in range(16)]
    v=[sum(b-a for a,b in edges if b==16-i) for i in range(16)]
    n=[sum(b-a==d for a,b in edges) for d in range(1,17)]
    r=[sum(a+1 for a,b in edges if b-a==d) for d in range(1,17)]
    return pack([a+b for a,b in zip(u,v)],[a-b for a,b in zip(u,v)]),pack(n,[2*r[i]-(17-i)*n[i] for i in range(16)])
def read(l,r):
    return ([(a+b)//2 for a,b in zip(unpack(l,EV),unpack(l,OD))],[(m+(17-i)*n)//2 for i,(n,m) in enumerate(zip(unpack(r,EV),unpack(r,OD)))])
if __name__=='__main__':
    src=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6'
    for k,s in enumerate(src.read_text().splitlines()):
        bits=''.join(f'{ord(c)-63:06b}' for c in s[1:]);E={(i,j) for j in range(1,17) for i in range(j) if bits[j*(j-1)//2+i]=='1'};L,R=encode(E);LL,RR=encode({(16-j,16-i) for i,j in E});assert (LL,RR)==(flip(L),flip(R));assert audit(LL,RR)==flip(audit(L,R));u,r=read(L,R);assert u==[sum(j-i for i,j in E if i==v) for v in range(16)] and r==[sum(i+1 for i,j in E if j-i==d) for d in range(1,17)]
        if k==0:assert (u[9],r[1])==(3,8) and (9,12) in E;print('decoded j start and offset 2:',u[9],r[1])
    print('actual reversal agrees for factors and product:',k+1,'records')
