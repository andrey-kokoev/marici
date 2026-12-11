"""Solver-free certificate: a legal midpoint relation has nearest alternative
at distance six. No top hinge. Index order: seed P Q R S N, right P S N,
slanted P Q N, left Q R S. Use read()'s actual order as a cross-check.
"""
from itertools import combinations
from functools import lru_cache
from check_cut_germs import read,frame


def verify():
    xs,t=read(0,hinges=(0,1,3));p,g=frame((1,0))
    assert xs==list(p)+[g(h,p[j]) for h,js in ((0,[0,3,4]),(1,[0,1,4]),(3,[1,2,3])) for j in js]
    bits='+--+-+-+-++--+--+--++-+-++--+--+--+++++---+--+-+++----+-+--++-++--+-+-++--+-++--+-++-++-+-+'
    edges=list(combinations(range(len(xs)),2));assert len(bits)==len(edges)
    base={e:1 if b=='+' else 2 for e,b in zip(edges,bits)}
    assert all(v in (0,base[e]) for e,v in t.items())
    quads=[tuple(combinations(f,2)) for f in combinations(range(len(xs)),4)]
    moves={e for e,v in t.items() if not v}
    @lru_cache(None)
    def obstruction(flips):
        for q in quads:
            if len({3-base[e] if e in flips else base[e] for e in q})==1:return q
        return None
    @lru_cache(None)
    def alternative(flips):
        q=obstruction(flips)
        if q is None:return True
        if len(flips)==5:return False
        # Any legal extension of this change set must change a pair in q.
        return any(alternative(flips|{e}) for e in q if e in moves-flips)
    assert obstruction(frozenset()) is None
    assert not any(alternative(frozenset([e])) for e in moves)
    cycle=[5,9,11,6,10,13]; es=[tuple(sorted(e)) for e in zip(cycle,cycle[1:]+cycle[:1])]
    assert set(es)<=moves and obstruction(frozenset(es)) is None
    print('Six-cycle signs:',[base[e] for e in es],'; minimum nonzero distance: 6')

if __name__=='__main__':verify()
