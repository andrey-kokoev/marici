"""Classify a marked contact row, with both completed pivot banks fixed."""
from itertools import combinations
from collections import Counter
from check_path_pivot_frames import frame

V=range(8)
pairs=list(combinations(V,2))
def f(i,j): return frame(i,j) or tuple(sorted((i,j))) in ((4,5),(6,7))
def mask(t): return sum(1<<x for x in t)
E=[mask(p) for p in pairs if f(*p)]
N=[mask(p) for p in pairs if not f(*p)]
I=[mask(t) for t in combinations(V,3) if not any(f(*p) for p in combinations(t,2))]
def contains(s, family): return any(s&t==t for t in family)
# Each marked row has four red contacts by the full-boundary pivot quota.
rows=[mask(t) for t in combinations(V,4) if not contains(mask(t),I)]
# 2+2 tetrahedra; the internal red adjacency on the blue bank is NOT f.
def compatible(i,j,a,b):
    return not contains(a&b,N) if f(i,j) else not contains(~(a|b),E)

def extensions():
    def grow(q,domains):
        i=len(q)
        if i==8:
            yield q;return
        for a in domains[0]:
            # 3 red-bank vertices forming a blue triangle cannot all see
            # one blue-bank vertex in blue. Red triangles there do not exist.
            if any(not f(j,i) and not f(k,i) and not f(j,k) and (255&~(q[j]|q[k]|a)) for j,k in combinations(range(i),2)):continue
            rem=[[b for b in dom if compatible(i,j,a,b)] for j,dom in enumerate(domains[1:],i+1)]
            if all(rem):yield from grow(q+(a,),rem)
    yield from grow((),[rows]*8)

def degrees(a): return tuple(sorted(sum(f(i,j) for j in V if i!=j and a>>j&1) for i in V if a>>i&1))
def squares(i,j):
    return sum(f(i,a) and f(a,b) and f(b,j) for a in V for b in V if len({i,j,a,b})==4)

def walks():
    # Traverse an edge on two squares, then continue twice along edges
    # on one square. No chosen orientation, numbering or target rows.
    return {mask((a,b,c,d)) for a in V for b in V for c in V for d in V
            if len({a,b,c,d})==4 and f(a,b) and squares(a,b)==2
            and f(b,c) and squares(b,c)==1 and f(c,d) and squares(c,d)==1}

if __name__=='__main__':
    panels=list(extensions()); expected=walks()
    assert len(expected)==16 and all(degrees(a)==(1,1,2,2) for a in expected)
    for x in V:
        tally=Counter(q[x] for q in panels)
        assert set(tally)==expected and set(tally.values())=={2}
        for y in V:
            anchored=[a for a in tally if a>>y&1]
            assert all({(a>>j)&1 for a in anchored}=={0,1} for j in V if j!=y)
    print(len(panels),'panels; each legal row is a two-square/one-square/one-square walk; two completions per row')
