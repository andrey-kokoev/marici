"""No complete-fill search. All clauses instantiated by the same rule for both bounds."""
from itertools import combinations
from collections import Counter
from check_square_frontier_chain import frontier,inverse


def write_step(g,m,tag,k,n,critical=True):
    old=set(g);new=list(range(len(g),n));p=new[0];V=range(n);e=lambda a,b:tuple(sorted((a,b)));known={e(i,j):j in g[i] for i,j in combinations(old,2)}
    paths=sorted(frontier(g,m,tag));ends=[{a,b} for a,_,b in paths]
    # Distinct fresh witnesses: no two endpoint sets can be joined by one
    # point without a first triangle. Slot names only fix a permutation.
    assert all(any(j in g[i] for i,j in combinations(A|B,2)) for A,B in combinations(ends,2))
    for v in old:known[e(v,p)]=False
    for x,A in zip(new[1:],ends):
        for i in A:known[e(i,x)]=True
    edges=list(combinations(V,2));qedges=lambda q:tuple(combinations(q,2));triples=list(map(qedges,combinations(V,3)));ks=list(map(qedges,combinations(V,k)))
    qs={z:[q for q in ks if z in q] for z in edges if z[1] in new};stars={i:[z for z in edges if i in z] for i in V}
    # Second neighbourhood is a legal previous-target state, bounded by its maximum order.
    lo=n-1-len(old);hi=k-1
    def propagate(D):
        while True:
            add={}
            def put(z,val):
                if D.get(z,val)!=val or add.get(z,val)!=val:raise ValueError
                if z not in D:add[z]=val
            for family,sign in ((triples,False),(ks,True)):
                for q in family:
                    if any(D.get(z)==sign for z in q):continue
                    rem=[z for z in q if z not in D]
                    if not rem:raise ValueError
                    if len(rem)==1:put(rem[0],sign)
            for s in stars.values():
                pos=sum(D.get(z)==True for z in s);rem=[z for z in s if z not in D]
                if pos>hi or pos+len(rem)<lo:raise ValueError
                if pos==hi or pos+len(rem)==lo:
                    for z in rem:put(z,pos!=hi)
            if critical:
                for z,family in qs.items():
                    if not any(all(t==z or D.get(t)!=True for t in q) for q in family):put(z,False)
            if not add:return D
            D.update(add)
    D=propagate(known.copy());gap0=len(edges)-len(D);probes=0
    while len(D)<len(edges):
        updates={}
        for z in edges:
            if z in D:continue
            for val in (False,True):
                try:propagate({**D,z:val})
                except ValueError:
                    assert z not in updates, 'both signs contradict the constraints'
                    updates[z]=not val;probes+=1
        if not updates:break
        D=propagate({**D,**updates})
    return {i:{j for j in V if i!=j and D.get(e(i,j))} for i in V},(gap0,probes,len(edges)-len(D))


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};stats=Counter()
    for a,r in seed.items():
        for h in r:
            m=a,h;g=seed;tag=None;seen={}
            def visit():
                obs=m,tag,frozenset((i,j,j in ns) for i,ns in g.items() for j in g if i!=j);assert seen.setdefault(len(g),obs)==obs
            visit()
            for _ in range(2):
                for k,n in ((4,8),(5,13)):
                    G,counts=write_step(g,m,tag,k,n);stats[k,counts]+=1;assert counts[-1]==0
                    g=G;tag=5;visit()
                for k,n in ((5,8),(4,5)):
                    (g,tag),=inverse(g,m,tag,k,n);visit()
    print(stats)

if __name__=='__main__':audit()
