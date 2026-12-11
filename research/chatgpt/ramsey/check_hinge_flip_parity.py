"""Count midpoint completions on named sites, with no SAT solver.
A fixed nonempty sign reversal acting on all completions requires even parity.
"""
from functools import lru_cache
from itertools import combinations
from check_cut_germs import read


def count(hs):
    xs,t=read(0,hinges=hs); missing=[e for e,v in t.items() if not v]
    bits={e:1<<i for i,e in enumerate(missing)}; allbits=(1<<len(missing))-1
    assert all(v in (0,1,2) for v in t.values())
    # Each surviving four requires at least one of its missing pairs to
    # have the opposite sign. Store that disjunction as a bit mask.
    need=[set(),set()]
    for f in combinations(range(len(xs)),4):
        es=list(combinations(f,2))
        for c in (1,2):
            if all(t[e] in (0,c) for e in es):
                need[2-c].add(sum(bits[e] for e in es if not t[e]))

    @lru_cache(None)
    def ways(p,n):
        free=allbits^(p|n);small=None
        for group,assigned,positive in ((need[0],p,True),(need[1],n,False)):
            for row in group:
                if row&assigned:continue
                left=row&free
                if not left:return 0
                if left&(left-1)==0:return ways(p|left,n) if positive else ways(p,n|left)
                if small is None or left.bit_count()<small.bit_count():small=left
        if small is None:return 1<<free.bit_count()
        bit=small&-small
        return ways(p|bit,n)+ways(p,n|bit)
    return ways(0,0)

if __name__=='__main__':
    for hs in ((0,),(0,1,3)):
        n=count(hs);assert n%2;print(hs,n)
