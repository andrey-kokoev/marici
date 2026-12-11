"""Post-write audit of the two matched and two crossed end-copy choices.
No claim about arbitrary copy footprints. No proof or endpoint chooses a row.
"""
from itertools import combinations
from test_seed_finish import before_preparation,run,forward_stages
from check_companion_side_growth import constraints
from check_preparation_rigidity import lex_rows,certified_unsat,reflection


AT_23={15:[(0,2,3,4,5,7,10,11,16),(0,1,3,4,6,7,8,9),(1,2,3,8,10,11,12,18),
           (2,4,5,6,7,12,18,19),(1,2,4,7,8,9,10,12,15),(0,1,2,5,6,9,12,17,21)],
       16:[(0,1,2,4,5,7,9,15),(0,2,5,6,10,11,12,16,17),(1,2,7,8,9,10,17),
           (0,1,3,7,9,10,11,12,18),(1,2,3,4,5,6,7,8,11,12,16,19),(1,2,3,4,6,8,9,12,15,20)]}


def matrix(g):return {e:e[1] in g[e[0]] for e in combinations(range(len(g)),2)}


def legal(M,n):
    assert len(M)==n*(n-1)//2
    for k,b in ((4,True),(5,False)):
        assert all(any(M[e]!=b for e in combinations(q,2)) for q in combinations(range(n),k))


def at_24(M,p):
    n=17;V=range(24);N={i for i in range(n) if i!=p and M[tuple(sorted((i,p)))]}
    # Each edge p--u is full. If a new vertex meets p it must miss all
    # of N, which already contains an independent four.
    for u in N:
        assert sum(M[tuple(sorted((u,v)))] for v in N-{u})==4
    assert any(all(not M[e] for e in combinations(q,2)) for q in combinations(N,4))
    ids={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e not in M)}
    cs=[[(1 if b else -1)*ids[e] for e,b in cl] for cl,_ in constraints(V,M)]
    cs.extend([ -ids[p,v]] for v in V[n:]);lex_rows(cs,ids,n,24,len(ids))
    return cs


def check():
    _,_,g=forward_stages(3,4,2);S=set(range(5));edge=(0,1);t=(3,5)
    h,p,_,_=before_preparation(g,S,edge,t);O=matrix(h)
    other,*_=before_preparation(g,{0,1,2,4,6},edge,t);reflection(h,(13,14,17),other)
    _,_,out,_=run(g,S,edge,t)
    # This involution of the order-15 matrix is NOT a symmetry fixing
    # the marked eight. Keep that eight and the input labels fixed when
    # comparing the rows of the two completions of the same order-15 graph.
    pi=dict(enumerate(range(24)))
    for i,j in ((0,1),(3,4),(5,8),(6,10),(7,12),(9,11),(15,16)):pi[i]=j;pi[j]=i
    mirror={tuple(sorted((pi[i],pi[j]))):b for (i,j),b in out.items()};legal(mirror,24)
    diff={e for e,v in O.items() if mirror[e]!=v}
    assert diff=={(7,15),(8,15),(5,16),(12,16)}
    paths=[{i for i in range(8) if out[i,j]} for j in (17,18)]
    assert all({i for i in range(8) if mirror[i,j]} not in paths for j in range(15,24))
    for v,rows in AT_23.items():
        M={e:(mirror[e] if e[1]==v else b) for e,b in O.items()};legal(M,17)
        w=dict(M)
        for j,R in enumerate(rows,17):w.update({(i,j):i in R for i in range(j)})
        legal(w,23)
        print('Reverse copy',v,': legal 23; no 24;',certified_unsat(at_24(M,p)),'checked RUP additions.',flush=True)

if __name__=='__main__':check()
