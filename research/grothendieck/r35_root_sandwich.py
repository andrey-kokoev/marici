"""Exact Cl(7,0) calculation in the sum-zero 6-plane. No path-count input.
Site probes are 7 times centered simplex vectors. Pair normals are unnormalized.
Tests the linear sum of sandwich differences, not a product or a single rotor.
"""
from itertools import combinations
N=7

def gp(x,y):
    z={}
    for a,i in x.items():
        for b,j in y.items():
            m=a;odd=0
            while m:
                bit=m&-m;m^=bit;odd^=(b&(bit-1)).bit_count()%2
            k=a^b;z[k]=z.get(k,0)+(-1 if odd else 1)*i*j
    return z

def probe(j):return {1<<i:7*(i==j)-1 for i in range(N)}
def step(x,edges):
    out={1<<i:0 for i in range(N)}
    for i,j in edges:
        n={1<<i:1,1<<j:-1};v=gp(gp(n,x),n)
        assert all(not c or mask.bit_count()==1 for mask,c in v.items())
        for k in out:
            # x - reflected(x) = x + n*x*n/2, since n^2=2.
            assert v.get(k,0)%2==0;out[k]+=x[k]+v.get(k,0)//2
    assert sum(out.values())==0;return out

def readout(edges,u,ws):
    x=step(step(probe(u),edges),edges)
    r=[sum(x[k]*v for k,v in probe(w).items()) for w in ws];assert all(i%49==0 for i in r)
    return [i//49 for i in r]
if __name__=='__main__':
    v,u,a,b,c,q,t=range(7);patch=[(v,j) for j in (u,a,b,c)]+[(u,q),(q,c),(t,b)]
    for F,expected in ((patch,[1,1,2]),(patch+[(u,t)],[1,2,2])):
        out=readout(F,u,[a,b,c]);assert out==expected==readout([(j,i) for i,j in reversed(F)],u,[a,b,c]);print(out)
    # Independent controls: every subset of the patch plus reveal, and every absent pair.
    edges=patch+[(u,t)];cases=0
    for m in range(1<<len(edges)):
        F=[e for k,e in enumerate(edges) if m>>k&1];A=[set() for _ in range(N)]
        for i,j in F:A[i].add(j);A[j].add(i)
        for i in range(N):
            W=[j for j in range(i+1,N) if j not in A[i]]
            assert readout(F,i,W)==[len(A[i]&A[j]) for j in W];cases+=len(W)
    print(cases,'absent-pair controls')
