"""Enumerate flexible cores through cover size four; extend using marked parts.
uv run --with igraph python ramsey_flexible_core_divisors.py
A flexible core has all vertices in some, but not every, maximum independent set.
"""
from math import comb, factorial, gcd, lcm
import igraph as ig

def cores(cap):
    level={()};out={(0,0):(1,1)}
    for s in range(2*cap+1):
        nxt=set()
        for es in level:
            g=ig.Graph(s,es);ind=[0]
            for i in range(s):
                nb=sum(1<<v for v in g.neighbors(i));ind += [t|1<<i for t in ind if not t&nb]
            a=max(t.bit_count() for t in ind);j=s-a
            if j>cap:continue
            mi=[t for t in ind if t.bit_count()==a];u=0;h=(1<<s)-1
            for t in mi:u|=t;h&=t
            if s and u==(1<<s)-1 and not h:
                b,r=out.get((j,s),(0,0));b=gcd(b,factorial(s)//g.count_automorphisms())
                for i in range(s):r=gcd(r,factorial(s-1)//g.count_automorphisms(color=[int(i==k) for k in range(s)]))
                out[j,s]=b,r
            if s<2*cap:
                for t in ind:
                    h=g.copy();h.add_vertices(1);h.add_edges([(i,s) for i in range(s) if t>>i&1]);nxt.add(tuple(sorted(h.permute_vertices(h.canonical_permutation()).get_edgelist())))
        level=nxt
    return out

def arrow(n,d,core):
    assert n>=2*d
    U=R=0
    for (j,s),(b,r) in core.items():
        c=d-j
        if c<0:continue
        t=n-c-s; w=comb(n,c)*comb(n-c,s);U=gcd(U,w*b)
        for z,f in [(c,b),(s,r),(t,b)]:
            if z:R=gcd(R,(w*z//n)*f)
    return U,R

if __name__=='__main__':
    core=cores(4);print(core)
    K=1
    for n in range(8,101):
        B=comb(n-1,3);U,R=arrow(n,4,core);assert not B%R;K=lcm(K,B//R)
    print('lcm of corrections n=8..100',K)
    for n in range(8,101):
        B=comb(n-1,3);U,R=arrow(n,4,core)
        if R!=B//gcd(B,K):print('fixed-K failure',n,B,R,B//gcd(B,K));break
    for n in range(8,21):
        B=comb(n-1,2);assert arrow(n,3,core)[1]==B//gcd(B,30)
        print(n,arrow(n,4,core))
