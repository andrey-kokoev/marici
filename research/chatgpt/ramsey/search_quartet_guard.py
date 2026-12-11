"""Diagnostic for the fixed-quartet hypothesis. Trial rows are alternatives
on the SAME legal 23-prefix, not vertices to be added simultaneously."""
from itertools import combinations
from check_three_edge_obstruction import base,matrix,constraints
from check_preparation_rigidity import lex_rows


def problem(k,*,enforce_first=False):
    V=range(23);f=matrix(base()[0]);f[7,14]=False;del f[12,14]
    ids={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e not in f)}
    def clause(cl,d):return [(1 if b else -1)*d[e] for e,b in cl]
    cs=[clause(cl,ids) for cl,w in constraints(V,f)]
    lex_rows(cs,ids,15,23,len(ids));aux=max(abs(i) for c in cs for i in c)
    cs23=[cl for cl,w in constraints(range(24),f) if w[-1]==23 and (w[1]<15 or (enforce_first and len(w)==4))];ds=[]
    for r in range(k):
        d={(i,23):aux+i+1 for i in V};aux+=23;ds.append(d)
        complete={**ids,**d};cs.extend(clause(cl,complete) for cl in cs23)
    for q in combinations(V,4):
        if q[1]<15:continue  # already has to be hit by each row if independent
        es=list(combinations(q,2));cs.append([ids[e] for e in es]+[d[i,23] for i in q for d in ds])
    return f,ids,ds,cs
