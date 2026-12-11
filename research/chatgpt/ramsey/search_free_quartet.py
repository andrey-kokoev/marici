"""All tail contacts free unless fixed in f. Search for a legal 23 with
no quartet common to all two-anchor trials. One witness row per possible
hit on 13..22 suffices, since the core trial hits exactly 0..12.
"""
from itertools import combinations
from check_quartet_alternatives import constraints


def formula(f,anchors=None):
    V=range(23);I={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e not in f)}
    def enc(c,d):return [(1 if b else -1)*d[e] for e,b in c]
    C=[enc(cl,I) for cl,w in constraints(V,f)];a=len(I);ds={}
    L=[cl for cl,w in constraints(range(24),f) if w[-1]==23 and w[1]<15]
    for j in range(13,23):
        d={(i,23):a+i+1 for i in V};a+=23;ds[j]=d[j,23];ids={**I,**d};C.extend(enc(cl,ids) for cl in L)
    for q in combinations(range(13,23),4):
        if anchors is not None and not anchors.intersection(q):continue
        es=list(combinations(q,2))
        if not any(f.get(e,False) for e in es):C.append([I[e] for e in es if e in I]+[ds[i] for i in q])
    return C,I,ds
