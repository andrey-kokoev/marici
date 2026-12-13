"""Run with uv run --with python-sat python check_marker_22.py."""
from collections import Counter
from itertools import combinations, product
from check_continuation import groups, rows
from search_slot_bound import host_graph


def audit():
    old = [v for v in range(25) if v not in (14,15,17)]
    host = host_graph(0)
    graph = [{j for j,u in enumerate(old) if u in host[v]} for v in old]
    def mask(*vs):
        return sum(1<<old.index(v) for v in vs)
    def labels(q):
        return tuple(v for i,v in enumerate(old) if q>>i&1)
    tri = list(groups(graph,3))
    fours = list(groups(graph,4))
    motifs = [(c,t&u,t^u) for (c,t),(d,u) in combinations(tri,2) if c==d and (t&u).bit_count()==2]
    print('graph-only candidates by marker color, tip color',Counter((c,int(b in host[a])) for c,e,q in motifs for a,b in [labels(q)]))
    # For a row carrying the marker at u but not v, changing either tip
    # must create a four-clique of the new color if both changes are illegal.
    # Enumerate those two witnesses and reject inconsistent partial rows.
    def guards(c,e,u,v):
        first = [t^u for b,t in fours if b!=c and t&u and not t&e]
        second = [t^v for b,t in fours if b==c and t&v and not t&u]
        for i in first:
            for j in second:
                if i&j:
                    continue
                same,opp = e|u|j,v|i
                if not any(t&(same if b==c else opp)==t for b,t in fours):
                    yield same,opp
    screen = Counter()
    for c,e,q in motifs:
        u = q&-q
        v = q^u
        counts = [sum(1 for _ in guards(c,e,x,y)) for x,y in [(u,v),(v,u)]]
        screen[sum(bool(n) for n in counts)]+=1
        if c and e==mask(5,9) and q==mask(6,24):
            assert counts==[0,6]
    print('number of orientations with possible guards',screen)
    # Fixed site sets from the enlarged sides, in old labels. Each tuple
    # gives sites fixed N, then sites fixed Y. No anchor values are used.
    sides = {
        31: [((0,1,3,5,6,7,12,21,23),(2,8,9,10,11,13,16,18,19,20,22,24)),
             ((1,5,6,8,9,10,11,21,22),(0,2,3,4,7,12,13,16,18,19,20,23,24))],
        36: [((0,1,2,8,12,20,21,24),(3,5,6,9,19)),((0,1,2,6,7,8,10,21),(3,5,9,24))],
        38: [((0,4,5,6,9,10,12,13,16,20,23),(1,2,7,11,18,19,24)),
             ((0,4,5,6,12,16,21,23),(2,3,7,8,9,11,13,19,20,22,24))]}
    xs = sorted(rows(graph))
    full = (1<<len(xs))-1
    ys = {v:sum(1<<i for i,x in enumerate(xs) if x>>j&1) for j,v in enumerate(old)}
    def select(n,y):
        result = full
        for v in n:
            result &= full^ys[v]
        for v in y:
            result &= ys[v]
        return result
    markers,domains = {},{}
    for a,(L,R) in sides.items():
        l,r = select(*L),select(*R)
        print('site',a,l.bit_count(),r.bit_count())
        assert (l.bit_count(),r.bit_count())=={31:(2,1),36:(180,270),38:(16,8)}[a]
        for side,pool in [(L,l),(R,r)]:
            assert set(side[0])=={v for v in old if not pool&ys[v]}
            assert set(side[1])=={v for v in old if not pool&~ys[v]}
        candidates = []
        for c,e,q in motifs:
            u,v = labels(q)
            if not set(labels(e))<=set(L[c])&set(R[c]):
                continue
            if u in R[c]:
                u,v = v,u
            if u in L[c] and v in R[c] and u in R[1-c] and v in L[1-c]:
                candidates.append((c,labels(e),u,v))
        assert len(candidates)=={31:10,36:1,38:0}[a]
        print('exact markers',candidates)
        # Opposite-color triangles sharing a vertex cannot occur together
        # on any row, even outside the selected domain.
        dual = [(labels(t),labels(u)) for c,t in tri if not c for b,u in tri
                if b and t&u and any(set(labels(t))<=set(X[0]) and set(labels(u))<=set(Y[1])
                                    for X,Y in ((L,R),(R,L)))]
        print('opposite-color markers',len(dual),dual[:2])
        print('opposite fixed coordinates',sorted((set(L[0])&set(R[1]))|(set(L[1])&set(R[0]))))
        common = [set(L[b])&set(R[b]) for b in (0,1)]
        stable = [(n,y) for n,y in dual if set(n)-set(y)<=common[0] and set(y)-set(n)<=common[1]]
        print('stable opposite markers',len(stable),stable[:2])
        markers[a] = [(next(iter(set(n)&set(y))),n,y,(n,y) in stable) for n,y in dual]
        domains[a] = l|r
        domain = select(*common)
        for c,edge,u,v in candidates:
            bad = domain & (full^(ys[u]^ys[v]))
            print('common literals domain',domain.bit_count(),'exceptions',bad.bit_count())
    audit_axes(markers,domains,ys,full,host,select,xs,old,tri,labels)
    # Independently check the no-guard conclusion on all legal rows.
    u,v = 6,24
    base = select((),(5,9))
    good1,good2 = ys[u]&~ys[v],ys[v]&~ys[u]
    legal = set(xs)
    for side in (good1,good2):
        indices = base&side
        locked = sum(x^mask(u) not in legal and x^mask(v) not in legal for j,x in enumerate(xs) if indices>>j&1)
        print('orientation',indices.bit_count(),'both flips illegal',locked)
        assert locked==(0 if side==good1 else 194)


def audit_axes(markers,domains,ys,full,host,select,xs,old,tri,labels):
    axes = {}
    for a,ms in markers.items():
        axes[a] = sorted({p for p,n,y,s in ms})
        print('axes',a,axes[a],'stable',sorted({p for p,n,y,s in ms if s}))
    triples = [t for t in product(*axes.values()) if len(set(t))==3]
    def color(t):
        return ''.join('NY'[v in host[u]] for u,v in combinations(t,2))
    assert len(triples)==42
    print('induced',len(triples),Counter(map(color,triples)))
    def cells(pairs):
        pools = [full]
        for pair in pairs:
            pools = [z&w for z in pools for w in pair]
        return pools
    def bits(t):
        return cells([(full^ys[v],ys[v]) for v in t])
    union = domains[31]|domains[36]|domains[38]
    print('domain intersections',[(a,b,(domains[a]&domains[b]).bit_count()) for a,b in combinations(domains,2)])
    print('raw patterns',Counter(sum(bool(z) for z in bits(t)) for t in triples))
    print('union patterns',Counter(sum(bool(z&union) for z in bits(t)) for t in triples))
    print('proposed',color((3,6,20)),[(z.bit_count(),(z&union).bit_count()) for z in bits((3,6,20))])
    tests = {m:(select(m[1],()),select((),m[2])) for ms in markers.values() for m in ms}
    counts = Counter()
    best = {}
    independent = set()
    complete = []
    for ms in product(*markers.values()):
        t = tuple(m[0] for m in ms)
        if len(set(t))<3:
            continue
        pools = cells([tests[m] for m in ms])
        k = sum(bool(z) for z in pools)
        stable = ms[0][3] and ms[2][3]
        counts[stable,k]+=1
        if k==8:
            independent.add(t)
            complete.append((ms,pools))
        score = k,min(z.bit_count() for z in pools),sum(z.bit_count() for z in pools)
        if stable not in best or score>best[stable][0]:
            best[stable] = score,ms,[z.bit_count() for z in pools]
    print('marker patterns',counts,'independent',sorted(independent),'best',best)
    assert sum(counts.values())==21627 and independent=={(7,24,13)} and len(complete)==8
    t = (7,24,13)
    print('unique triple',color(t),'union',[(z&union).bit_count() for z in bits(t)])
    axes_mask = sum(1<<old.index(v) for v in t)
    carrier = [(c,select((),labels(q)) if c else select(labels(q),())) for c,q in tri]
    cube_sets = []
    for ms,pools in complete:
        domain = sum(pools)
        backgrounds = Counter(x&~axes_mask for j,x in enumerate(xs) if domain>>j&1)
        cubes = [x for x,n in backgrounds.items() if n==8]
        cube_sets.append(set(cubes))
        print('complete',ms,'rows',domain.bit_count(),'cubes',sorted(cubes))
        if ms!=best[False][1]:
            continue
        print('domain overlap',[(a,(d&domain).bit_count()) for a,d in domains.items()])
        contacts = Counter()
        for j,x in enumerate(xs):
            if not domain>>j&1:
                continue
            block = [0,0]
            for c,z in carrier:
                if z>>j&1:
                    block[c]|=z
            i = next(i for i,z in enumerate(pools) if z>>j&1)
            for k in range(i+1,8):
                contacts[i,k] += (pools[k]&~(block[0]&block[1])).bit_count()
        assert contacts[0,7]==16984 and pools[0].bit_count()*pools[7].bit_count()==25536
        print('contact counts',[(i,k,n,pools[i].bit_count()*pools[k].bit_count()) for (i,k),n in contacts.items() if n])
    bases = set.intersection(*cube_sets)
    assert bases=={249400,773688} and all(len(s)==4 for s in cube_sets)
    assert 249400^773688==1<<old.index(22)
    free = axes_mask | (1<<old.index(22))
    # These two triangles block both mutual colors for every pair of rows
    # in the common four-dimensional cube, regardless of the free bits.
    for c,vs in [(0,(0,1,2)),(1,(10,11,20))]:
        q = sum(1<<old.index(v) for v in vs)
        assert (c,q) in tri and not q&free and (249400 if c else ~249400)&q==q
    print('common bases',sorted(bases),'free',labels(free),'fixed Y',labels(249400))


if __name__=='__main__':
    audit()
