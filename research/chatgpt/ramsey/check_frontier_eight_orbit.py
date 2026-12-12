"""Enumerate the ten-edge legal eights and certify transitivity on the 13-site child."""
from itertools import combinations
from check_frontier_local_writes import write_step


def run():
    p={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for tag,k,n in [(None,4,8),(5,5,13)]:
        p,stats=write_step(p,(0,1),tag,k,n); assert stats[-1]==0
    pairs=lambda s: combinations(s,2)
    bad=[set(q) for q in combinations(p,4) if all(j not in p[i] for i,j in pairs(q))]
    eights={frozenset(q) for q in combinations(p,8) if sum(j in p[i] for i,j in pairs(q))==10 and not any(b.issubset(q) for b in bad)}
    def permutations(a):
        if len(a)==len(p):yield a;return
        for v in p:
            if v not in a and all((j in p[len(a)])==(w in p[v]) for j,w in enumerate(a)):
                yield from permutations(a+(v,))
    for f in permutations(()):
        cycle=[0];v=f[0]
        while v!=0:cycle.append(v);v=f[v]
        if len(cycle)!=13:continue
        old=s=frozenset(range(8));orbit=set()
        while s not in orbit:
            orbit.add(s);s=frozenset(f[v] for v in s)
        assert s==old and orbit==eights and len(orbit)==13
        print('color-preserving cycle:',cycle,'; distinct ten-edge eights:',len(orbit));return
    raise AssertionError('no 13-cycle')

if __name__=='__main__':run()
