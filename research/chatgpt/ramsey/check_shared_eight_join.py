"""Feasibility diagnostic for the specified common-eight identification, not a builder."""
from itertools import combinations
from collections import Counter


def clauses(a, b):
    a, b = list(a), list(b)
    a += sorted(set(range(13))-set(a)); b += sorted(set(range(17))-set(b))
    edges = {}; variables = {}
    for vertices, coords, n, diffs in [(range(13), a, 13, {1,5,8,12}),
            ([*range(8),*range(13,22)], b, 17, {1,2,4,8,9,13,15,16})]:
        for (i,x),(j,y) in combinations(zip(vertices,coords),2):
            value = (x-y)%n in diffs
            assert edges.setdefault((i,j),value)==value
    for i in range(8,13):
        for j in range(13,22): variables[i,j]=len(variables)+1
    result=set()
    for k,red in [(4,True),(5,False)]:
        for group in combinations(range(22),k):
            pairs=list(combinations(group,2))
            if all(edges.get(e,red)==red for e in pairs):
                result.add(tuple((-1 if red else 1)*variables[e] for e in pairs if e in variables))
    return result


def closure(start, cs):
    """Consequences of one premise; return the first contradiction if forced."""
    have={start}
    while True:
        before=len(have)
        for c in cs:
            if have.intersection(c): continue
            left=[x for x in c if -x not in have]
            if not left:return True
            if len(left)==1:have.add(left[0])
        if len(have)==before:return False

def feasible(cs):
    if not cs: return True
    size=min(map(len,cs))
    if size==0: return False
    lit=Counter(x for c in cs if len(c)==size for x in c).most_common(1)[0][0]
    return any(feasible([c-{-v} for c in cs if v not in c])
               for v in ([lit] if size==1 else [lit,-lit]))


def placements(n,d):
    old=[(),(0,),(),(0,2),(1,2),(),(0,2,5),(3,5)]
    ps=[(0,1)]
    for contacts in old[2:]:
        ps=[p+(x,) for p in ps for x in range(n) if x not in p and
            all(((x-y)%n in d)==(j in contacts) for j,y in enumerate(p))]
    return ps


if __name__=='__main__':
    A=placements(13,{1,5,8,12}); B=placements(17,{1,2,4,8,9,13,15,16})
    print('normalized placements',len(A),len(B))
    hist=Counter(feasible([set(c) for c in sorted(clauses(a,b))]) for a in A for b in B)
    print('22-vertex amalgams feasible?',hist)
