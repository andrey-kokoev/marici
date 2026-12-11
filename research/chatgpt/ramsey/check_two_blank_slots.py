"""All fills of 13 blank links. No specified roles, symmetry, or target rows."""
from itertools import combinations
from collections import Counter


def audit():
    rim=range(5);o,x,y=5,6,7;vs=range(8)
    edges={e for e in combinations(rim,2) if (e[1]-e[0]) in (1,4)}
    blank=[e for e in combinations(vs,2) if e[1]>=x];allpairs=set(combinations(vs,2))
    tri=[set(combinations(q,2)) for q in combinations(vs,3)]
    four=[set(combinations(q,2)) for q in combinations(vs,4)]
    fills=[]
    for mask in range(1<<len(blank)):
        E=edges|{e for i,e in enumerate(blank) if mask>>i&1}
        if any(t<=E for t in tri) or any(f.isdisjoint(E) for f in four):continue
        fills.append(E-edges)
    forced=set.intersection(*fills);absent=set(blank)-set.union(*fills)
    assert forced=={(o,x),(o,y)} and absent=={(x,y)}
    pairs=[tuple(frozenset(i for i in rim if (i,z) in E) for z in (x,y)) for E in fills]
    sizes=Counter((len(a),len(b)) for a,b in pairs)
    for a,b in pairs:
        for one,other in ((a,b),(b,a)):
            if len(one)==1:
                i,=one;assert other=={(i+1)%5,(i-1)%5}
    print(len(blank),len(fills),forced,absent,sizes)

if __name__=='__main__':audit()
