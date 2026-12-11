"""Hilbert coefficients for bipartite four-stay product tests; no graphs or rank matrices."""
from math import comb


def product(a,b):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(len(a))]


def symmetric(a,k):
    # k h_k = sum_{i=1}^k A(x^i) h_{k-i} (symmetric-power identity).
    n=len(a); h=[[1]+[0]*(n-1)]
    for j in range(1,k+1):
        c=[0]*n
        for i in range(1,j+1):
            term=product([a[t//i] if t%i==0 else 0 for t in range(n)],h[j-i]);c=[x+y for x,y in zip(c,term)]
        assert all(x%j==0 for x in c);h.append([x//j for x in c])
    return h[-1]


def ranks(d):
    L=[int(i>=1) for i in range(d+1)];s2=symmetric(L,2);s3=symmetric(L,3)
    g2=[(i if i>=2 else 0)-s2[i] for i in range(d+1)]
    lg=product(L,g2);g3=[(comb(i+1,2)-1 if i>=4 else 4 if i==3 else 0)-s3[i]-lg[i] for i in range(d+1)]
    assert min(g2+g3)>=0
    return list(map(sum,zip(symmetric(L,4),product(s2,g2),symmetric(g2,2),product(L,g3))))


if __name__=='__main__':
    R=ranks(64)
    for d in range(5,len(R)):
        m=d//2;remainder=(m+1)*(m+2)*(2*m+3)//6 if d%2 else 2*comb(m+2,3)
        assert R[d]+remainder==comb(d+2,3)-d-3
    print('labels  products  target  remainder')
    for n in (9,10,12,14,16,18,20,24):
        d=n-4;target=comb(d+2,3)-d-3;print(n,R[d],target,target-R[d])
