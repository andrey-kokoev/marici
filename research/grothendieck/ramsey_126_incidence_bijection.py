"""Explicit local reversible code for the 126-to-126 subfamilies. No matching search."""
from itertools import combinations,product

L=(1,2,3); R=(4,5,6); B=(3,4,5,6); pair=(1,2)
def e(i,j):return tuple(sorted((i,j)))
def edges(A):return set(combinations(sorted(A),2))
def read_source(G):
    E=G & edges(B); X,Y=({j for j in B if e(i,j) in G} for i in pair)
    for p in R:
        u,v=sorted(set(R)-{p});M={e(3,p),e(u,v)}
        if (M<=E if len(E)<4 else M==edges(B)-E):break
    else:raise ValueError('no matching')
    if len(E)==3:
        cross,=E-M; b=int(p in cross); l=1 if u in cross else 2
        ends={i for i in B if sum(i in edge for edge in E)==1}
        others=sorted(edges(B)-E-{tuple(sorted(ends))}); syms=others+[tuple(sorted(ends))]
        i,j=(syms.index(tuple(sorted(s))) for s in (X,Y))
    elif len(E)==4:
        l=3;b=int(p not in X);i=j=2
    else:
        l=3;b=int(p in X);s=int(v in X); a=(3 in X)!=(3 in Y); c=(u in X)!=(u in Y)
        if a and c:i,j=s,1-s
        elif a:i,j=s,2
        elif c:i,j=2,s
        else:raise ValueError('equal transversals')
    return p,l,b,i,j

def make_target(code):
    p,l,b,i,j=code;A,N=(L,R) if b==0 else (R,L);mid=p if b==0 else l;hit=l if b==0 else p
    leaves=sorted(set(N)-{mid});rest=sorted(set(A)-{hit});syms=[[leaves[0]],[leaves[1]],leaves]
    return frozenset({e(7,h) for h in A}|{e(mid,h) for h in leaves}|{e(hit,mid)}|{e(h,x) for h,z in zip(rest,(i,j)) for x in syms[z]})

def legal(G):
    return all(not edges(t)<=G for t in combinations(range(1,8),3)) and all(not edges(t).isdisjoint(G) for t in combinations(range(1,8),4))

def sources():
    for m in (2,3,4):
        for es in combinations(edges(B),m):
            for X,Y in product(combinations(B,2),repeat=2):
                G=frozenset(set(es)|{e(1,7),e(2,7)}|{e(1,x) for x in X}|{e(2,y) for y in Y})
                if legal(G):yield G

def targets():
    for A,N in [(L,R),(R,L)]:
        base={e(7,h) for h in A};cross=[e(a,x) for a in A for x in N]
        for es in combinations(edges(N),2):
            for m in range(1<<9):
                G=frozenset(base|set(es)|{q for k,q in enumerate(cross) if m>>k&1})
                if legal(G):yield G

if __name__=='__main__':
    S=set(sources());T=set(targets());C={read_source(s) for s in S};images={make_target(c) for c in C}
    assert len(S)==len(C)==len(T)==126 and images==T
    print('126 distinct sources -> 126 distinct codes -> all 126 independently generated targets')
