"""Joint stay positions for any fixed two-cover template. The prefix sizes, not
witness embeddings, are summed; a graph with several covers is counted once.
"""
from fractions import Fraction
from itertools import product,combinations
from math import comb,factorial,prod
from collections import Counter
from ramsey_mark_closure_rank import rank
from ramsey_reachable_word_basis import order_counts_cached,code


def C(n,k):return comb(n,k) if 0<=k<=n else 0


def law(counts,edge):
    # Outside types in mask order: neither, first, second, both.
    n=2+sum(counts);bins=Counter()
    for a,b in product((0,1),repeat=2):
        for r in product(*(range(c+1) for c in counts)):
            j=a+b+sum(r);t=edge*a*b+a*(r[1]+r[3])+b*(r[2]+r[3]);deg=max([0,edge*a*b+a*(r[1]+r[3]),edge*a*b+b*(r[2]+r[3])]+[a*(v&1)+b*(v>>1) for v in range(4) if r[v]])
            if t==deg:bins[j,t]+=prod(comb(c,h) for c,h in zip(counts,r))
    def tail(i,j):
        total=0
        for (size,t),w in bins.items():
            if size!=j:continue
            f=Fraction(1)
            if i and t:f-=Fraction(i,j)*(1-Fraction(C(j-1-t,i-1),C(j-1,i-1)))
            total+=w*f
        return Fraction(total,comb(n,j))
    return {(i,j):tail(i-1,j-1)-tail(i,j-1)-tail(i-1,j)+tail(i,j) for j in range(3,n+1) for i in range(2,j)}


def graph(counts,edge):
    g=[2*edge,edge]
    for m,c in enumerate(counts):
        for _ in range(c):
            for v in (0,1):
                if m>>v&1:g[v]|=1<<len(g)
            g.append(m)
    return tuple(g)


def check():
    for n in range(4,12):
        tests=[]
        for d in range(2,n-1):
            for l in range(d):
                counts=(n-d-2,l,0,d-l);v=law(counts,0);tests.append(v);assert sum(v.values())==1 and not v[2,3]
                if n<=8:
                    g=graph(counts,0);raw=order_counts_cached(code(g));assert all(raw.get(''.join('S' if k in (i,j) else 'I' for k in range(1,n+1)),0)==p*factorial(n) for (i,j),p in v.items())
        h=rank(tests);assert h==comb(n-1,2)-1;print('order, rank',n,h)
    # Complete small template check, allowing adjacent centers and multiple covers.
    num=0
    for counts in product(range(5),repeat=4):
        if sum(counts)>5:continue
        for e in (0,1):
            if e and counts[3]:continue
            g=graph(counts,e);n=len(g);raw=order_counts_cached(code(g))
            if not all(u.count('S')==2 for u in raw):continue
            L=law(counts,e);assert all(L[tuple(i for i,x in enumerate(u,1) if x=='S')]*factorial(n)==w for u,w in raw.items()) and sum(L.values())==1;num+=1
    print('small exact two-cover templates checked',num)
    from ramsey_closed_graded_layer import exhaustive,edges
    for n in range(4,7):
        totals=Counter()
        for c in product(range(n-1),repeat=4):
            if sum(c)!=n-2:continue
            for e in (0,1):
                if e and c[3]:continue
                g=graph(c,e);t=sum(s.bit_count() for s in g)//2
                if t==max(s.bit_count() for s in g):continue
                q=sum(all(not (s&~((1<<i)|(1<<j))) for v,s in enumerate(g) if v not in (i,j)) for i,j in combinations(range(n),2))
                w=Fraction(comb(n,2)*factorial(n-2),q*prod(map(factorial,c)))
                for k,p in law(c,e).items():totals[k]+=w*p
        levels=[exhaustive(k) for k in range(n+1)];ref=Counter()
        for mask,a in levels[n].items():
            if a!=n-2:continue
            grades=[levels[k][mask&((1<<comb(k,2))-1)] for k in range(n+1)];ref[tuple(i for i in range(1,n+1) if grades[i]==grades[i-1])]+=1
        assert +totals==ref
        print('full labeled population check',n,sum(totals.values()))

if __name__=='__main__':check()
