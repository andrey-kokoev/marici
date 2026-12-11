"""Full chain control without output charts. Two comparison predicates remain.
Generate forward candidates by clauses, not the reference stage writers."""
from itertools import combinations
from pysat.solvers import Solver
from check_chain_pole_inverse import cuts
from check_chain_cut_comparisons import reads


def candidates(g,k,n):
    old=len(g);vs=range(n);pole=old;E={q:i for i,q in enumerate(combinations(vs,2),1)}
    with Solver(name='g4') as s:
        for (i,j),v in E.items():
            if j<old:s.add_clause([v if j in g[i] else -v])
            if j==pole:s.add_clause([-v])
        for size,sign in ((3,-1),(k,1)):
            for q in combinations(vs,size):s.add_clause([sign*E[e] for e in combinations(q,2)])
        # Canonicalize the fresh names only. Prefix auxiliaries need not be blocked.
        aux=max(E.values())
        for j in range(pole+1,n-1):
            prefix=[]
            for i in g:
                a,b=E[i,j],E[i,j+1];s.add_clause(prefix+[-a,b]);aux+=1
                s.add_clause(prefix+[a,b,aux]);s.add_clause(prefix+[-a,-b,aux]);prefix=[-aux]
        while s.solve():
            M=set(s.get_model());out={i:set() for i in vs}
            for (i,j),v in E.items():
                if v in M:out[i].add(j);out[j].add(i)
            s.add_clause([-v if v in M else v for v in E.values()]);yield out


def lower(mid,low,m,o):
    a,h=m;n,=low[h]-{a};b,=low[n]-{h};w,=low[a]&low[b]
    return {frozenset(mid[v]&low.keys()) for v in mid[o]}=={frozenset((a,b)),frozenset((w,))}


def histories(g,m,o):
    for _,mid,t in cuts(g,m,o,5,8):
        for _,low,tag in cuts(mid,m,t,4,5):
            if tag is None and lower(mid,low,m,o) and reads(g,mid,low,m,o)[1]==2:yield mid,low


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for a,ns in seed.items():
        for h in ns:
            m=a,h;g=seed;seen={}
            def visit(G,tag):
                state=(m,tag,frozenset((i,j,j in r) for i,r in G.items() for j in G if i!=j));assert seen.setdefault(len(G),state)==state
            visit(g,None)
            for _ in range(2):
                # Select only candidates whose live-state inverse agrees with the input.
                opts=[]
                for M in candidates(g,4,8):
                    o=len(g)
                    if any(L==g and tag is None and lower(M,L,m,o) for _,L,tag in cuts(M,m,o,4,5)):opts.append(M)
                mid,=opts;visit(mid,o)
                top,=[G for G in candidates(mid,5,13) if [M for M,_ in histories(G,m,o)]==[mid]];visit(top,o)
                back,_low=next(histories(top,m,o));visit(back,o)
                g,=[L for _,L,tag in cuts(back,m,o,4,5) if tag is None and lower(back,L,m,o)];visit(g,None)
    print('10 marks passed two complete chart-free round trips')

if __name__=='__main__':audit()
