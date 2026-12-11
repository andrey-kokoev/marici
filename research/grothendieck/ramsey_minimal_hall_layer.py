"""Fixed-outside saturated boards: first failure size and its leading base.
Run: python research/grothendieck/ramsey_minimal_hall_layer.py
No catalogue or fitted coefficients. All graph vertices and rows are labeled.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, perm
from pathlib import Path
import csv

from ramsey_fixed_outside_series import coefficients, evaluate, outside_graphs


def exceptional(k):
    """Histogram of one outside vertex's extension count, by tight row pattern."""
    full = (1 << k)-1
    result = Counter()
    for rows in product(range(1, full+1), repeat=k-1):
        if any(sum(bool(r & x) for r in rows)<x.bit_count() for x in range(1,full)):
            continue
        choices=sum(2**sum(not (r & neighbors) for r in rows) for neighbors in range(full+1))
        result[choices] += 1
    return result


def pair_loss(ind, a, m):
    """Positive sum over fibers of vertices used by exactly one row."""
    def partitions(mask):
        if not mask:
            yield ()
            return
        bit=mask & -mask
        for block in ind:
            if bit & block and block & mask==block:
                for others in partitions(mask^block): yield (block,*others)
    full=(1<<m)-1
    total=0
    for d in range(1,full+1):
        r=d^full
        for blocks in partitions(d):
            if len(blocks)==d.bit_count() or len(blocks)>a: continue
            # For vertices of R store two masks: covered >=1 and >=2 times.
            states={(0,0):1}
            for c in (*blocks,*(0 for _ in range(a-len(blocks)))):
                options=[s for s in ind if not s & d and (s|c) in ind]
                nxt=Counter()
                for (one,two),n in states.items():
                    for s in options: nxt[one|s,two|(one&s)]+=n
                states=nxt
            total+=perm(a,len(blocks))*states.get((r,r),0)
    return total


def matching_dp(ind, arms, m):
    # Bit X in the state means that independent set X can be matched into
    # distinct prefix rows. One board prefix has one state, even if many
    # matchings exist. A new row can match at most one new vertex per match.
    targets=[sum(1<<x for x in ind if x.bit_count()<=k) for k in range(m+1)]
    @lru_cache(None)
    def step(state,row):
        new=state
        for x in ind:
            if not state>>x&1 and any(x&(1<<v) and row&(1<<v) and state>>(x^(1<<v))&1 for v in range(m)):
                new |= 1<<x
        return new
    states={1:1}
    for _ in range(arms):
        following=Counter()
        for state,count in states.items():
            for row in ind:
                following[step(state,row)]+=count
        states=following
    return [sum(count for state,count in states.items() if state & target==target) for target in targets]


if __name__=='__main__':
    with Path(__file__).with_name('ramsey_saturated_direct.csv').open(newline='') as f:
        audit={(int(r['labels']),int(r['alpha'])):int(r['predicted']) for r in csv.DictReader(f)}
    for m in (2,3,4):
        layers=[Counter() for _ in range(m+1)]
        for ind in outside_graphs(m):
            # At a=m+2 the root test never discards an outside graph.
            check=matching_dp(ind,m+2,m)
            assert pair_loss(ind,m+2,m)==check[1]-check[2]
            previous=Counter({(len(ind),0):1})
            for k in range(1,m+1):
                current=coefficients(ind,k)
                loss=previous.copy();loss.subtract(current)
                assert evaluate(loss,m+2)==check[k-1]-check[k]
                layers[k].update(loss); previous=Counter(current)
        for k,loss in enumerate(layers[1:],1):
            h=2**(m-k)
            hist=exceptional(k)
            predicted=comb(m,k)*sum(c*s**(m-k) for s,c in hist.items())
            top={key:c for key,c in loss.items() if key[0]>=h and c}
            assert top=={(h,k-1):predicted},(m,k,top)
            print(f'm={m}, k={k}: leading coefficient {predicted} of E({h},{k-1}); loss at a={m+2}: {evaluate(loss,m+2)}')
        for a in (4,5,6):
            if a<=m: continue
            raw=sum(len(ind)**a for ind in outside_graphs(m))
            accepted=raw-sum(evaluate(f,a) for f in layers[1:])
            if (m+1+a,a) in audit: assert accepted==audit[m+1+a,a]
            print(f'  a={a}: {accepted} accepted')
    print('Exceptional triple patterns:',dict(sorted(exceptional(3).items())))
