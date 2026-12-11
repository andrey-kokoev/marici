"""Double a marked two-color graph; delete only copies, never edit a link.
Copies keep the old internal colors. Compare literal vs reversed cross links.
"""
from itertools import combinations
from collections import Counter


def double_reduce(old,k,cross_flip=False,twin_first=True):
    n=len(old)
    def hit(i,j):
        a,b=i%n,j%n
        if a==b:return twin_first
        return (b in old[a]) ^ (cross_flip and (i<n)!=(j<n))
    bad=[q for q in combinations(range(2*n),k) if len({hit(i,j) for i,j in combinations(q,2)})==1]
    initial=len(bad);removed=[]
    while bad:
        c=Counter(i for q in bad for i in q if i>=n);v=min(c,key=lambda i:(-c[i],i));removed.append(v);bad=[q for q in bad if v not in q]
    kept=[i for i in range(2*n) if i not in removed];g=[{j for j,y in enumerate(kept) if i!=j and hit(x,y)} for i,x in enumerate(kept)]
    assert all({j for j in r if j<n}==old[i] for i,r in enumerate(g[:n]))
    assert all(len({j in g[i] for i,j in combinations(q,2)})==2 for q in combinations(range(len(g)),k))
    return g,initial,removed

if __name__=='__main__':
    P=[{(i-1)%5,(i+1)%5} for i in range(5)];Q={i*i%17 for i in range(1,17)};R=[{j for j in range(17) if (j-i)%17 in Q} for i in range(17)]
    for flip in (False,True):
        for twin in (False,True):
            s,a,_=double_reduce(P,4,flip,twin);h,b,_=double_reduce(s,5,flip,twin);z,c,_=double_reduce(R,5,flip,twin)
            print(f'flip={flip}, twin_first={twin}: 5->{len(s)}->{len(h)} (bad {a},{b}); 17->{len(z)} (bad {c})')
