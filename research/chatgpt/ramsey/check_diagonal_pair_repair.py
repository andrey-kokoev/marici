"""All ordered pairs of legal contact rows on the fixed 17, at conference cap 45."""
from collections import Counter
from itertools import combinations
from check_diagonal_balance_filter import signed_product, conference
from check_diagonal_forcing import monochrome, rows
from check_diagonal_obstruction_onset import family, gram, passes


def symmetries(g):
    d = {}
    def extend():
        if len(d) == len(g):
            yield tuple(d[i] for i in g)
            return
        free = set(g)-set(d.values())
        def options(i):
            return [j for j in free if all((k in g[i]) == (v in g[j]) for k,v in d.items())]
        _, i, opts = min((len(o), i, o) for i in set(g)-d.keys() for o in [options(i)])
        for j in opts:
            d[i] = j
            yield from extend()
            del d[i]
    yield from extend()


def test(s, t, a, d, b, c, e):
    # u,v are signed rows, s,t their sums, b=u.v, a,c,d entries of [u v]' S [u v].
    # Old block of 45I-S_child^2-J is 28I-UU', U=[u v]. Invert by Woodbury.
    # The remaining 2x2 Schur complement is multiplied by 28*(121-b*b).
    det = 121-b*b
    if det <= 0:
        return False  # singular boundary handled by caller
    def correction(x,y,z,w):
        return 11*(x*z+y*w)+b*(x*w+y*z)
    p,q = a+e*b+s, c+17*e+t
    r,l = c+17*e+s, d+e*b+t
    left = (28*26-(323-s*s+2*e*(c+t)))*det-correction(p,q,p,q)
    right = (28*26-(323-t*t+2*e*(c+s)))*det-correction(r,l,r,l)
    cross = (-28*(b+1)-(18*b-s*t+e*(a+d+s+t)+17))*det-correction(p,q,r,l)
    return left >= 0 and right >= 0 and left*right >= cross*cross


def build(h, u, v, e):
    g = {i:ns.copy() for i,ns in h.items()}
    for i,row in [(17,u),(20,v)]:
        g[i] = set(row)
        for j in row:
            g[j].add(i)
    if e == 1:
        g[17].add(20)
        g[20].add(17)
    return g


def prefix_repairs(g):
    # Keep the 17 and the two intervening rows. Test all edits to the
    # two source-contact rows with the mutual link unchanged.
    edits = [(i,j) for i in (17,20) for j in range(17)]
    for size in (1,2,3):
        found = []
        for changes in combinations(edits,size):
            z = {i:g[i] & set(range(21)) for i in range(21)}
            for i,j in changes:
                z[i] ^= {j}
                z[j] ^= {i}
            for i,j in changes:
                y = j in z[i]
                common = {v for v in set(z)-{i,j} if (v in z[i]) == (v in z[j]) == y}
                if any(monochrome(z,common,y,2 if y else 3)):
                    break
            else:
                if passes(gram(z,range(21)),45):
                    assert not any(monochrome(z,z,True,4)) and not any(monochrome(z,z,False,5))
                    found.append(changes)
        if found:
            return found
    return []


def run():
    seed = {i:{(i-1)%5,(i+1)%5} for i in range(5)}
    _, h, graphs = family(seed,(0,1))
    assert conference(h)
    autos = list(symmetries(h))
    data = {}
    for bits in rows(h,(4,5)):
        u = frozenset(i for i,y in enumerate(bits) if y)
        x = [2*y-1 for y in bits]
        sx = signed_product(h,x)
        data[u] = (sum(x), sum(i*j for i,j in zip(x,sx)), sx)
    assert len(data) == 7991
    def safe(u,v,e):
        w = u & v if e == 1 else set(h)-u-v
        return not any(monochrome(h,w,e == 1,2 if e == 1 else 3))
    def ok(u,v,e,check=False):
        s,a,sx = data[u]
        t,d,_ = data[v]
        b = 17-2*len(u^v)
        c = 2*sum(sx[j] for j in v)
        result = test(s,t,a,d,b,c,e)
        if abs(b) == 11 or check:
            direct = passes(gram(build(h,u,v,e),[*h,17,20]),45)
            if abs(b) != 11:
                assert direct == result, (s,t,a,d,b,c,e)
            result = direct
        return result
    for label,g in graphs.items():
        u,v = (frozenset(g[i] & set(h)) for i in (17,20))
        assert safe(u,v,1) and not ok(u,v,1,True)
        assert 12 in u and ok(u-{12},v,1,True)
        assert all(j not in g[i] or (i,j)==(12,17) for i,j in combinations((1,6,12,17,19),2))
        repairs = prefix_repairs(g)
        print(label,'21-site nearest repairs',len(repairs),repairs[:6])
        for site,old,fixed in [(17,u,v),(20,v,u)]:
            for e in (1,-1):
                wins = [w for w in data if safe(w,fixed,e) and ok(w,fixed,e)]
                nearest = min((len(w^old) for w in wins),default=None)
                changes = [sorted(w^old) for w in wins if len(w^old)==nearest]
                print(label,site,'Y' if e==1 else 'N',len(wins),'min',nearest,'changes',changes[:12])
                for w in wins:
                    if len(w^old)==nearest:
                        assert ok(w,fixed,e,True)
    # Partition first rows by exact automorphisms. Second rows range over all labels.
    remaining = set(data)
    counts = Counter()
    while remaining:
        u = next(iter(remaining))
        orbit = {frozenset(p[i] for i in u) for p in autos}
        assert orbit <= remaining
        remaining -= orbit
        for v in data:
            for e in (1,-1):
                if safe(u,v,e):
                    counts[e,ok(u,v,e)] += len(orbit)
    print('ordered pairs by (link, pass):', counts)


if __name__ == '__main__':
    run()
