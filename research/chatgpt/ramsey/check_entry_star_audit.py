"""External feasibility audit: classify first neighborhoods of the entry vertex.
Do not use this diagnostic to choose a row, a build phase, or a stop.
"""
from itertools import combinations
from check_preparation_rigidity import certified_unsat,reflection
from check_boundary_orientation import legal,matrix
from check_finish_edge_bound import masks,rup
from test_seed_finish import forward_stages,before_preparation
from check_companion_side_growth import constraints


def stars(h,p,*,distinct=True):
    n=len(h);N=sorted(h[p]);adj={v:set(h[v])&set(N) for v in N}
    W={3,4,6,10}
    assert W<=set(N) and all(not adj[i]&W for i in W)
    if distinct:assert all(len(adj[i])==3 for i in W)
    # Every added first neighbor must hit W, since W is independent.
    # Each member of W can take only one new neighbor here (degree <=4).
    # Thus the traces on N are nonempty and DISTINCT; sorting loses no case.
    levels=[[(adj,())]]
    while levels[-1]:
        out=[]
        for G,seq in levels[-1]:
            V=sorted(G);q4=[set(q) for q in combinations(V,4) if all(j not in G[i] for i,j in combinations(q,2))];x=n+len(seq)
            # Triangle-free, with no independent five: the new row must
            # be independent, hit every independent four and have size <=4.
            for d in range(1,5):
                for row in combinations(V,d):
                    R=set(row);trace=tuple(i for i in row if i in N)
                    if seq and (trace<seq[-1] or (distinct and trace==seq[-1])):continue
                    if any(len(G[i])>=4 or G[i]&R for i in R) or not all(R&Q for Q in q4):continue
                    out.append(({**{i:G[i]|({x} if i in R else set()) for i in V},x:R},seq+(trace,)))
        levels.append(out)
    return levels[:-1]


def case_formula(h,p,G,seq):
    n=len(h);V=range(24);new=range(n,n+len(seq));others=range(new.stop,24)
    f={e:e[1] in h[e[0]] for e in combinations(range(n),2)}
    for j in V[n:]:f[p,j]=j in new
    for j in new:
        for i in G:
            if i<j:f[i,j]=i in G[j]
    ids={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e not in f)}
    cs=[[(1 if b else -1)*ids[e] for e,b in cl] for cl,_ in constraints(V,f)]
    aux=len(ids)
    for j in others[:-1]:
        guard=[]
        for i in range(new.stop):
            if i==p:continue
            a,b=ids[i,j],ids[i,j+1];cs.append(guard+[-a,b]);aux+=1
            cs.extend((guard+[a,b,aux],guard+[-a,-b,aux]));guard=[-aux]
    return f,ids,cs


def base():
    _,_,g=forward_stages(3,4,2);h,p,_,_=before_preparation(g,set(range(5)),(0,1),(3,5));n=p+2
    return [r&set(range(n)) for r in h[:n]],p


EXTRA_23=[(0,4,5,8,9,13),(1,3,5,8,9,11,13),(6,7,8,10,12,13,15,16),
          (0,2,3,4,5,6,7,8,11,12,15),(2,3,4,6,9,10,16,17),
          (0,1,2,3,6,8,9,11,12),(1,2,4,5,7,9,10,12,20),(0,1,4,6,10,11,14,15,19)]


def check():
    h,p=base();n=len(h);levels=stars(h,p)
    assert [len(level) for level in levels]==[1,21,77,16]
    # Regularity, unlike a named pair of copies, is intrinsic to the star.
    regular=[seq for level in levels for G,seq in level if all(len(r)==4 for r in G.values())]
    assert regular==[((0,4,10),(1,3,6))]
    # Separate saturation of the OLD edges from the mutual link of the
    # copies. Both mutual colors pass the local test; only first reaches
    # 24 by the end-copy rigidity theorem.
    deficient={v for v in h[p] if len(h[v]&h[p])==3}
    assert deficient=={0,1,3,4,6,10}
    filled=[(seq,16 in G[15]) for level in levels[:3] for G,seq in level if all(len(G[v])==4 for v in deficient)]
    assert sorted(filled)==[(regular[0],False),(regular[0],True)]
    m=matrix(h)
    for j,R in enumerate(EXTRA_23,n):m.update({(i,j):i in R for i in range(j)})
    legal(m,23);assert sum(m[p,j] for j in range(n,23))==3
    _,_,sq=forward_stages(3,4,2);other,*_=before_preparation(sq,{0,1,2,4,6},(0,1),(3,5))
    reflection(h,(13,14,15),[r&set(range(n)) for r in other[:n]])
    steps=[]
    for G,seq in levels[3]:
        _,_,cs=case_formula(h,p,G,seq)
        steps.append(0 if rup([masks(c) for c in cs],0,0) else certified_unsat(cs))
    print('Three new first neighbors: legal at 23; excluded at 24 in all 16 stars. RUP additions:',steps)

if __name__=='__main__':check()
