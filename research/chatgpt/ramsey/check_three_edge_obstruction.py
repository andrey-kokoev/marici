"""Direct near-extension check. A single anchored second five fails at 24.
The three first edges below are all in the old prefix, not in the tail."""
from itertools import combinations
from check_missed_interior_caps import base,matrix,legal,CASES
from check_companion_side_growth import constraints,implications


def near():
    h,p=base();m=matrix(h);m[7,14]=False
    rows=[(0,1,3,6,9,14),(1,2,4,7,10,11,14,15),(1,2,3,5,7,10,12,14),
          (4,5,6,7,9,11,15,16),(3,4,6,7,8,10,12,13,18),
          (2,3,5,7,8,11,12,15,16),(0,1,3,4,5,6,8,9,11,17,19),
          (0,1,2,3,6,7,8,9,10,11,12,18),(1,2,4,5,6,9,12,15,17,20)]
    for j,r in enumerate(rows,15):m.update({(i,j):i in r for i in range(j)})
    return m


def forced_misses(f,quartet,preliminary=()):
    # Do not pin ANY contact of 23. Use only obligations with at least two
    # vertices in 0..14. Under each proposed hit, close signed implications.
    assert all(j<23 for _,j in f)
    cs=[(cl,w) for cl,w in constraints(range(24),f) if sum(i<15 for i in w)>=2]
    E=[(i,23) for i in range(23)]
    assert all(not f[e] for e in combinations(quartet,2))
    known={}
    for i in preliminary+quartet:
        assert implications(cs,E,{**known,(i,23):True}) is None
        known[i,23]=False


def check():
    m=near();q=(13,16,21,22,23)
    legal({e:v for e,v in m.items() if e[1]<23},23)
    assert constraints(range(24),m)==[([],q)]
    groups=[]
    for a,b in [(1,4),(1,11),(2,6)]:
        assert m[a,b]
        groups.append({j for j in q if m[a,j] and m[b,j]})
    assert groups==[{13,16,21,23},{16,21,22},{13,22,23}]
    assert all(any({a,b}<=g for g in groups) for a,b in combinations(q,2))
    forced_misses({e:v for e,v in m.items() if e[1]<23},q[:-1])
    print('Only failure:',q,'; all four misses persist with the last row free.')
    # Independent controls: the earlier first-side cap witnesses. Their
    # last-row implications need not use the same quartet or edge cover.
    for omitted,_,rows in CASES:
        f=matrix(base()[0]);f.update({(i,14):False for i in omitted})
        for j,r in enumerate(rows,15):f.update({(i,j):i in r for i in range(j)})
        legal(f,23)
        quartet=(13,17,18,19) if len(omitted)==2 else (13,19,20,21)
        forced_misses(f,quartet,() if len(omitted)==2 else (14,))
        print('Control',omitted,'forced misses',quartet)

if __name__=='__main__':check()
