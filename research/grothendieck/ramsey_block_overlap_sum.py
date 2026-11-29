"""Sum whole classes of overlap patterns at once. Normalize by random pair
verdicts. An uncolored support graph splits into blocks at articulation sites;
each selected demand is a clique and lies in exactly one block. The signed
probability weight thus multiplies over blocks. Compute ONLY primitive block
weights for this small oracle. Use labeled block decomposition/Lagrange
inversion to recover total avoidance. No enumeration of demand families."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb,factorial
from ramsey_union_weight_transform import free_flags

def coeff(n,r,P):
    a=list(free_flags(n,r,P));size=len(a)
    for i in range(len(P)):
        b=1<<i
        for s in range(0,size,2*b):
            for j in range(s,s+b):a[j+b]-=a[j]
    return a

def block(n,G,P):
    adj=[0]*n;full=(1<<n)-1
    for i,(v,w) in enumerate(P):
        if G>>i&1:adj[v]|=1<<w;adj[w]|=1<<v
    for omit in range(n):
        V=full^(1<<omit);seen=V&-V;todo=seen
        while todo:
            b=todo&-todo;todo^=b;new=adj[b.bit_length()-1]&V&~seen;seen|=new;todo|=new
        if seen!=V:return False
    return True

def primitive(n,j,k):
    P=list(combinations(range(n),2));M=len(P);N=1<<M;full=N-1;a=coeff(n,j,P);b=coeff(n,k,P);w={}
    for red,u in enumerate(a):
        if not u:continue
        rest=full^red;s=rest
        while True:
            if b[s]:w[red|s]=w.get(red|s,0)+u*b[s]
            if not s:break
            s=(s-1)&rest
    return sum((Q(z,1<<g.bit_count()) for g,z in w.items() if g and z and block(n,g,P)),Q())

def assemble(B):
    # R=x exp(B'(R)) for rooted connected support, p=exp(C) for all supports.
    N=len(B)-1;c=[Q(0)];p=[Q(1)]
    for n in range(1,N+1):
        exp=[Q(1)] # coefficients of exp(n B'(t)) through n-1
        for h in range(1,n):exp.append(sum(i*n*B[i+1]*exp[h-i]/factorial(i) for i in range(1,h+1))/h)
        c.append(Q(factorial(n-1),n)*exp[n-1]);p.append(sum(comb(n-1,s-1)*c[s]*p[n-s] for s in range(1,n+1)))
    return p
if __name__=='__main__':
    B=[Q(0),Q(0)]+[primitive(n,3,4) for n in range(2,7)];p=assemble(B);ans=[u*(1<<comb(n,2)) for n,u in enumerate(p)];print('primitive weights',B);print('avoid',ans);assert ans==[1,1,2,7,40,322,2812]
