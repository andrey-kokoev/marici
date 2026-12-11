"""Tag the isolated point at order 6. Carry its identity, not its coordinates."""
from itertools import permutations
from ramsey_forward_constructor import forward_stages


def read_eight(g,mark,o):
    a,h=mark
    via,=g[h]-{a}; b,=g[via]-{h}
    new,=[v for v in g[o] if len(g[v])==2]
    centre,=g[new]-{o}
    return new,(a,b),centre


def audit():
    rows=list(forward_stages(3,4,2))[-1]
    for p in permutations(range(8)):
        def stage(n):return {p[i]:{p[j] for j in rows[i] if j<n} for i in range(n)}
        o,=[v for v,r in stage(6).items() if not r]
        g=stage(8);new,ends,centre=read_eight(g,(p[0],p[1]),o)
        assert (ends,centre)==((p[0],p[2]),p[3])
        assert {v:r-{new} for v,r in g.items() if v!=new}==stage(7)
    print('40320 relabelings: tag read at 6; ordered ends, centre and predecessor recovered at 8')

if __name__=='__main__':audit()
