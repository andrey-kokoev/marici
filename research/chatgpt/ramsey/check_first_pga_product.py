"""Exact product test in span{1,e0} of plane PGA, with e0*e0=0.
Fixed six-site chart; a distinct bit for each ordered sign and the mark.
No floating point or projective rescaling of the stored coefficients.
"""
from check_first_pentagon_incidence_return import initial_pair,two_arm_step,shared_square


def edge(i,j,sign):
    return 1 << (6+2*(6*i+j)+sign)


def encode(g,mark):
    n=len(g); a,b=mark
    assert n<=6 and a<n and b<n
    bits=(1<<n)-1 | 1<<(78+6*a+b)
    for i in range(n):
        for j in range(n):
            if i!=j: bits |= edge(i,j,int(j in g[i]))
    return (1,bits)


def gp(x,y):
    a,b=x;c,d=y
    return a*c,a*d+b*c


def audit():
    p,_=two_arm_step(initial_pair());mark=(0,1);g,_,_=shared_square(p,mark)
    A=encode(p,mark);B=encode([r&set(range(6)) for r in g[:6]],mark)
    delta=(1<<5)+sum(edge(i,5,0)+edge(5,i,0) for i in range(5))
    assert not A[1]&delta
    M=(1,delta); inv=(1,-delta); x=A
    for _ in range(2):
        x=gp(x,M);assert x==B and x[1]&A[1]==A[1]
        x=gp(x,inv);assert x==A
    assert gp(M,inv)==(1,0)
    print('exact PGA products: A -> B -> A -> B -> A')

if __name__=='__main__':audit()
