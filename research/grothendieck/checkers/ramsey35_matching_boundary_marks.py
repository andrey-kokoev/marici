"""Dihedral control for CONSTR-MIX-01. Arms 0..3, singleton/pair core 4..11, root 12."""
from itertools import combinations, permutations


def graph(offset):
    edge=lambda i,j:tuple(sorted((i,j)))
    g=set()
    for i in range(4):
        s=4+i; p=8+i
        for u,v in [(12,i),(i,s),(i,p),((i+1)%4,p),(s,4+(i+1)%4),(p,8+(i+2)%4),(s,8+(i+offset)%4)]:g.add(edge(u,v))
    assert len(g)==26
    assert not any(all(e in g for e in combinations(t,2)) for t in combinations(range(13),3))
    assert not any(all(e not in g for e in combinations(t,2)) for t in combinations(range(13),5))
    return g


def lift(f):
    cores=[{j,(j+1)%4} for j in range(4)]
    mapped=[{f[i] for i in pair} for pair in cores]
    if any(pair not in cores for pair in mapped):return None
    return list(f)+[4+j for j in f]+[8+cores.index(pair) for pair in mapped]+[12]


if __name__=='__main__':
    g,h=graph(1),graph(2)
    for marks in [(),(0,),(0,2),(0,1)]:
        same=swap=0
        for f in permutations(range(4)):
            if any(f[i]!=i for i in marks):continue
            p=lift(f)
            if not p:continue
            image={tuple(sorted((p[i],p[j]))) for i,j in g}
            assert image in (g,h)
            same+=image==g;swap+=image==h
        print(marks,same,swap)
