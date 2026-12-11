"""Build an exact Finish(a+1+m,a,a) formula with fixed m, variable a.
Only Python's standard library. Default replay derives the m=1,2,3 strips.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
import csv


def outside_graphs(m):
    pairs = list(combinations(range(m), 2))
    triples = [sum(1 << pairs.index(e) for e in combinations(s, 2)) for s in combinations(range(m), 3)]
    for graph in range(1 << len(pairs)):
        if any(graph & t == t for t in triples):
            continue
        edges = [(1 << u) | (1 << v) for i, (u, v) in enumerate(pairs) if graph >> i & 1]
        yield [s for s in range(1 << m) if all(s & e != e for e in edges)]


def coefficients(independent, max_size=None, excess=0):
    """Coefficients in binom(d,j)*h**(d-j) for the parent bound d+excess.

    The root bound is separate. Use max_size to truncate the Hall tests.
    """
    assert excess >= 0
    events = [x for x in independent if excess < x.bit_count() and
              (max_size is None or x.bit_count()<=max_size)]
    out = Counter()
    for choose in range(1 << len(events)):
        selected = [x for i,x in enumerate(events) if choose >> i & 1]
        sign = -1 if len(selected) % 2 else 1
        # A failed X meets at most |X|-excess-1 rows.
        # The smallest failed sets forbid all hits.
        forbidden = 0
        for x in selected:
            if x.bit_count() == excess+1:
                forbidden |= x
        demands = [x for x in selected if x.bit_count() > excess+1]
        caps = tuple(x.bit_count()-excess-1 for x in demands)
        patterns = Counter(tuple(int(bool(row & x)) for x in demands)
                           for row in independent if not row & forbidden)
        zero = tuple(0 for _ in demands)
        h = patterns.pop(zero)  # rows missing the union of all selected sets
        states = {zero: 1}
        j = 0
        while states:
            out[h,j] += sign * sum(states.values())
            following = Counter()
            for state,count in states.items():
                for delta,multiple in patterns.items():
                    new = tuple(x+y for x,y in zip(state,delta))
                    if all(x<=limit for x,limit in zip(new,caps)):
                        following[new] += count*multiple
            states = following
            j += 1
    return {key:c for key,c in out.items() if c}


def evaluate(terms,a):
    return sum(c*comb(a,j)*h**(a-j) for (h,j),c in terms.items() if j<=a)


def direct(independent,a):
    # Separate check: matching a maximal independent set must be possible
    # simultaneously as a test, but it can use a different matching per set.
    maximal = [x for x in independent if not any(x!=y and x&y==x for y in independent)]
    def can_match(x,rows):
        used = {0}
        while x:
            bit=x&-x; x^=bit
            used={s|(1<<i) for s in used for i,row in enumerate(rows) if row&bit and not s>>i&1}
        return bool(used)
    return sum(all(can_match(x,rows) for x in maximal) for rows in product(independent,repeat=a))


if __name__=='__main__':
    with Path(__file__).with_name('ramsey_saturated_direct.csv').open(newline='') as f:
        audit={(int(r['labels']),int(r['alpha'])):int(r['predicted']) for r in csv.DictReader(f)}
    with Path(__file__).with_name('ramsey_saturated_degree.csv').open(newline='') as f:
        candidate={(int(r['labels']),int(r['alpha'])):int(r['candidates']) for r in csv.DictReader(f)}
    for m in (1,2,3):
        by_max={}
        raw=Counter()
        for ind in outside_graphs(m):
            raw[len(ind),0]+=1
            b=max(x.bit_count() for x in ind)
            terms=coefficients(ind)
            by_max.setdefault(b,Counter()).update(terms)
            if m==3:
                assert evaluate(terms,4)==direct(ind,4)
        stable=Counter()
        for t in by_max.values(): stable.update(t)
        lost=raw.copy(); lost.subtract(stable)
        top=2**(m-1)
        assert {key:c for key,c in lost.items() if c and key[0]>=top}=={(top,0):m*top}
        print(f'm={m}:',sorted((key,c) for key,c in stable.items() if c))
        for a in (3,4,5,6):
            val=sum(evaluate(t,a) for b,t in by_max.items() if b<a)
            if a<=5:
                assert val==audit[m+a+1,a]
                assert evaluate(stable,a)==candidate[m+a+1,a]
            elif m==3: assert val==sum(direct(ind,a) for ind in outside_graphs(m))
            print(f'  a={a}, L={m+a+1}: {val}')
