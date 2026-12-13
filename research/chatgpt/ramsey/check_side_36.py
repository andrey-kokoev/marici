"""Reconstruct the local domain without omitted sites or anchor values.
Run with uv run --with python-sat python check_side_36.py.
"""
from collections import Counter
from check_continuation import rows, groups
from search_slot_bound import host_graph


def audit():
    old = [v for v in range(25) if v not in (14,15,17)]
    host = host_graph(0)
    graph = [{j for j,u in enumerate(old) if u in host[v]} for v in old]
    def mask(*vs):
        return sum(1<<old.index(v) for v in vs)
    triangles = list(groups(graph,3))
    def has(x,c,t):
        return (x if c else ~x)&t==t
    xs = sorted(rows(graph))
    assert len(xs)==41982
    # Each clause below specifies the sites covered by common triangles.
    def matches(x,n,y):
        return not x&n and x&y==y
    L = [x for x in xs if matches(x,mask(0,1,2,8,12,20,21,24),mask(5,6,9,19))]
    R = [x for x in xs if matches(x,mask(0,1,2,6,7,8,10,21),mask(5,9,24))]
    assert (len(L),len(R))==(180,270)
    right = [x for x in R if not (x&mask(23) and x&mask(4,22))]
    assert len(right)==100
    left_t,right_t = mask(5,6,9),mask(5,9,24)
    A,B = mask(3,16,22),mask(11,13,19)
    assert all((1,t) in triangles for t in (left_t,right_t,A,B))
    def blade(x):
        return 4*has(x,1,right_t)+2*has(x,1,B)+has(x,1,A)
    def wedge(x,y):
        u,v = blade(x),blade(y)
        return not u&v and bool((u|v)&4)
    for x in L+R:
        assert has(x,1,left_t) != has(x,1,right_t)
        assert has(x,1,right_t)==bool(x&mask(24))== (not x&mask(6))
        assert has(x,0,mask(0,1,2))
    print('side tests on 450 rows',Counter((int(bool(x&mask(6))),int(bool(x&mask(24)))) for x in L+R))
    print('blade counts',Counter(map(blade,L+right)))
    # All same-side pairs are blocked by the common N and side Y triangles.
    # For cross pairs check the exact kernel using old Y triangles only.
    allowed = {t for c,t in triangles if c==1 and any(has(x,1,t) for x in L) and any(has(x,1,t) for x in R)}
    assert allowed=={A,B,mask(3,4,23),mask(3,22,23),mask(4,9,23),mask(9,22,23)}
    C,D = mask(3,4,23),mask(3,22,23)
    assert all(has(x,1,mask(3,9)) for x in L+R)
    def code(x):
        return (blade(x)&3)+4*has(x,1,C)+8*has(x,1,D)
    # Two zero-code rows recover the sides by contact alone. Their edge
    # also connects both stars, so the bipartition is unique up to reversal.
    l0 = min(x for x in L if not code(x))
    r0 = min(x for x in R if not code(x))
    def pair(x,y):
        return any(not any(has(x,c,t) and has(y,c,t) for b,t in triangles if b==c) for c in (0,1))
    assert [x for x in L+R if pair(l0,x)]==R
    assert [x for x in L+R if pair(r0,x)]==L
    print('side recovery witnesses',l0,r0)
    errors = Counter()
    for y in R:
        for x in L:
            legal = not any(has(x&y,1,t) for t in allowed)
            assert legal==(not code(x)&code(y))
            if wedge(x,y)!=legal:
                errors[y]+=1
    print('errors on 450 rows',sum(errors.values()),'affected right rows',len(errors))
    assert set(right)==set(R)-errors.keys()
    # Maximize the number of rows for the fixed two-test rule. Rows with
    # identical codes have identical error neighbors, so take whole types.
    lc,rc = Counter(map(code,L)),Counter(map(code,R))
    options = []
    for subset in range(1<<len(lc)):
        keep = {v for j,v in enumerate(lc) if subset>>j&1}
        other = {w for w in rc if all(v&w&3 or not v&w for v in keep)}
        l,r = sum(lc[v] for v in keep),sum(rc[w] for w in other)
        options.append((l+r,l*r,l,r))
    assert max(options)==(350,21600,80,270)
    assert max(o[1] for o in options)==23600
    print('maximum rows',max(options),'maximum cross pairs',max(options,key=lambda v:v[1]))
    print('right rows passing all 180 tests',len(R)-len(errors))
    # Compare the side markers outside the selected domain.
    for n,y in [(mask(0,1,2,8,21),mask(5,9)),(0,mask(5,9))]:
        print('larger domain',Counter((has(x,1,left_t),has(x,1,right_t)) for x in xs if matches(x,n,y)))


if __name__=='__main__':
    audit()
