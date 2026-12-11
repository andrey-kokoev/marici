"""Pair exclusions for adjoining a vertex to a [4,4] neighborhood.
All indices are old edges, old triples, or their endpoints. No proposed rows.
"""
from itertools import combinations


def blocked_split(g,V):
    V=sorted(V);ban={False:{},True:{}}
    for a,b in combinations(V,2):
        c=b in g[a]
        common=[v for v in V if v not in (a,b) and all((v in g[i])==c for i in (a,b))]
        for t in combinations(common,3):
            if all((j in g[i])!=c for i,j in combinations(t,2)):
                ban[c][a,b]=t;break
    forced={False:{},True:{}}
    key=lambda i,j:tuple(sorted((i,j)))
    for c in (False,True):
        for i in V:
            others=[j for j in V if key(i,j) in ban[c]]
            for a,b in combinations(others,2):
                if (a,b) in ban[not c]:
                    forced[not c][i]=(a,b);break
    for c in (True,False):
        for a,b in ban[c]:
            if a in forced[c] and b in forced[c]:
                return c,(a,b),forced,ban
    return None

if __name__=='__main__':
    from check_slot_roles import state
    g=state();V=set(range(len(g)))-g[18]-{18};proof=blocked_split(g,V);assert proof
    c,(a,b),forced,ban=proof
    for i in (a,b):
        j,k=forced[c][i];print(i,'forced',c,'by',j,k,ban[c][j,k])
    print('incompatible:',a,b,ban[c][a,b])
