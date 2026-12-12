"""Compare single-step costs with exact continuation counts. Build two rows by SAT."""
from collections import Counter
from pysat.solvers import Solver
from check_diagonal_capacity_step import capacity, extend, family, loss, monochrome, pentagon_rule, rows


def plan(g):
    # Variables 1..n, n+1..2n are two contact rows. The last is the mutual link.
    n = len(g)
    link = 2*n+1
    with Solver() as sat:
        for c in (0,1):
            sign = 1-2*c
            for q in monochrome(g,g,c,4):
                for offset in (1,n+1):
                    sat.add_clause([sign*(offset+i) for i in q])
            for q in monochrome(g,g,c,3):
                sat.add_clause([sign*link]+[sign*(offset+i) for offset in (1,n+1) for i in q])
        if not sat.solve():
            return None
        model = set(sat.get_model())
        return (tuple(int(i+1 in model) for i in g),
                tuple(int(i+n+1 in model) for i in range(n+1)))


def audit(g):
    a,b = plan(g)
    child = extend(extend(g,a),b)
    assert all(not any(monochrome(child,child,c,5)) for c in (0,1))
    # A bit per old monochromatic triangle. A row creates a four-clique
    # exactly when none of its three contacts breaks the triangle's color.
    tris = list(capacity(g,3))
    masks = [[sum(1<<k for k,(c,q) in enumerate(tris) if i in q and x != c)
              for x in (0,1)] for i in g]
    def active(bits):
        broken = 0
        for i,x in enumerate(bits):
            broken |= masks[i][x]
        return ((1<<len(tris))-1)^broken
    hist = Counter()
    examples = {}
    for bits in rows(g,(5,5)):
        key = loss(g,bits), active(bits).bit_count()
        hist[key] += 1
        samples = examples.setdefault(key,[])
        if len(samples)<2:
            samples.append(bits)
    l = min(i for i,j in hist)
    q = min(j for i,j in hist)
    at_l = sorted(j for i,j in hist if i == l)
    at_q = sorted(i for i,j in hist if j == q)
    best = max(i-j for i,j in hist)
    print('rows',hist.total(),'min L',l,'Q range',at_l[0],at_l[-1],
          'min Q',q,'L range',at_q[0],at_q[-1],'max L-Q',best,
          'at min L',l-at_l[0],l-at_l[-1],flush=True)
    keys = [(l,at_l[0]),(l,at_l[-1]),(at_q[0],q),min(k for k in hist if k[0]-k[1]==best)]
    for key in dict.fromkeys(keys):
        counts = []
        for u in examples[key]:
            h = extend(g,u)
            assert sum(capacity(h,3).values())-sum(capacity(g,3).values()) == 4*(key[0]-key[1])
            counts.append(sum(1 for _ in rows(h,(5,5))))
        print(key,'multiplicity',hist[key],'sample continuations',counts,flush=True)


if __name__ == '__main__':
    seed = {i:{(i-1)%5,(i+1)%5} for i in range(5)}
    _,_,options = family(seed,(0,1))
    grow = pentagon_rule(options)
    for label,g in options.items():
        print(label,flush=True)
        audit(grow(g))
