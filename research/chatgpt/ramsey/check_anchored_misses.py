"""Conditional order-24 test: retain only cliques that touch the fixed prefix.
Name a forbidden clique in the nine new vertices; do not assume it is legal.
"""
from itertools import combinations
from check_missed_interior_caps import base,matrix
from check_companion_side_growth import constraints


def formula(n,k,first):
    f=matrix(base()[0]);f[7,14]=False;del f[12,14]
    V=range(n);f.update({e:first for e in combinations(range(15,15+k),2)})
    ids={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e not in f)}
    C=[[(1 if b else -1)*ids[e] for e,b in cl] for cl,w in constraints(V,f) if min(w)<15]
    aux=len(ids)
    for group in (range(15,15+k),range(15+k,n)):
        for j in list(group)[:-1]:
            guard=[]
            for i in range(15):
                a,b=ids[i,j],ids[i,j+1];C.append(guard+[-a,b]);aux+=1
                C.extend((guard+[a,b,aux],guard+[-a,-b,aux]));guard=[-aux]
    return f,ids,C


def check():
    from check_preparation_rigidity import certified_unsat
    # Not a stand-alone proof of the primary implication. This excludes
    # *additional*, illegal matrices accepted by an old-vertex-only test.
    for k,b in [(5,False),(4,True)]:
        print('Tail clique',k,'first',b,'checked additions',certified_unsat(formula(24,k,b)[2]))
    # At 23 the distinction is real: every old-vertex test passes, but
    # there is one forbidden second five entirely in the eight additions.
    f=matrix(base()[0]);f[7,14]=f[12,14]=False
    rows=[(3,4,6,7,8,12,14),(2,5,6,7,9,10,12),(1,3,5,6,7,8,11,12,13),
          (0,4,5,7,8,9,10,12,13),(0,1,2,4,6,7,10,11,12,14),
          (0,2,3,8,9,11,15,16),(0,1,4,5,10,11,15,16,18,20),
          (0,1,2,3,4,5,8,9,15,17)]
    for j,r in enumerate(rows,15):f.update({(i,j):i in r for i in range(j)})
    assert constraints(range(23),f)==[([],tuple(range(15,20)))]

if __name__=='__main__':check()
