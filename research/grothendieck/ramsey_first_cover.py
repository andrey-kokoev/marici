"""Count disjoint labeled minimum-cover families using lower label bounds."""
from collections import Counter
from itertools import combinations
from math import comb


def classes(labels,k):
    n=len(labels); pairs=list(combinations(range(k),2))
    for bits in range(1<<len(pairs)):
        H=[0]*k
        for j,(u,v) in enumerate(pairs):
            if bits>>j&1:H[u]|=1<<v;H[v]|=1<<u
        if any(H[u]&H[v] for u,v in pairs if H[u]>>v&1):continue
        types=[s for s in range(1<<k) if not any(s>>u&1 and s&H[u] for u in range(k))]
        for choices in combinations(range(n-k+len(types)-1),len(types)-1):
            cuts=(-1,)+choices+(n-k+len(types)-1,);c=[b-a-1 for a,b in zip(cuts,cuts[1:])];used=[(s,v) for s,v in zip(types,c) if v]
            hits={t:sum(v for s,v in used if s&t) for t in types if t}
            if any(v<t.bit_count() for t,v in hits.items()):continue
            tight=[t for t,v in hits.items() if v==t.bit_count()];deg=Counter()
            for i in range(k):deg[H[i].bit_count()+hits[1<<i]]+=1
            for s,v in used:deg[s.bit_count()]+=v
            for C in combinations(labels,k):
                outside=sorted(set(labels)-set(C));parts=[]
                for s,v in used:
                    bound=max((C[(t&-t).bit_length()-1] for t in tight if t&s),default=-1);parts.append((bound,s,v))
                yield C,H,outside,sorted(parts,reverse=True),deg


def ways(out,parts):
    w=1;placed=0
    for bound,s,v in parts:
        eligible=sum(x>bound for x in out)-placed
        if eligible<v:return 0
        w*=comb(eligible,v);placed+=v
    return w


def generate(C,H,out,parts):
    old=frozenset((u,v) for i,u in enumerate(C) for j,v in enumerate(C) if i<j and H[i]>>j&1)
    def place(rem,p,edges):
        if p==len(parts):yield edges;return
        b,s,v=parts[p]
        for X in combinations([x for x in rem if x>b],v):
            more={tuple(sorted((x,u))) for x in X for i,u in enumerate(C) if s>>i&1}
            yield from place(rem-set(X),p+1,edges|more)
    yield from place(set(out),0,old)


def check():
    # Exhaustive reference by edge count: generate triangle-free graphs by legal rows.
    def graphs(n):
        if not n:yield frozenset();return
        for g in graphs(n-1):
            for s in range(1<<(n-1)):
                if not any(s>>i&s>>j&1 for i,j in g):yield g|{(i,n-1) for i in range(n-1) if s>>i&1}
    for n,k in [(5,2),(6,3),(7,4)]:
        vertices=range(n);ref=set();degs=Counter()
        covers=lambda g,c:all(i in c or j in c for i,j in g)
        for g in graphs(n):
            if any(covers(g,c) for c in combinations(vertices,k-1)):continue
            if any(covers(g,c) for c in combinations(vertices,k)):ref.add(g);degs[sum(0 in e for e in g)]+=1
        actual=set();hist=Counter()
        for C,H,out,parts,deg in classes(vertices,k):
            w=ways(out,parts)
            if not w:continue
            for d,m in deg.items():hist[d]+=w*m
            emitted=0
            for g in generate(C,H,out,parts):
                assert g not in actual;actual.add(g);emitted+=1
            assert w==emitted
        assert actual==ref and hist==Counter({d:n*v for d,v in degs.items()});print(n,k,len(actual),sorted(degs.items()),flush=True)

if __name__=='__main__':check()
