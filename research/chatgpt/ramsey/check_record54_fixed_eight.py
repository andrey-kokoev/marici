"""Largest [4,4] support in record 54 that retains the named frontier eight."""
from itertools import combinations
from check_frontier_13_into_24 import decode, write_step


def run():
    g = decode(r'W?CX@cmQdOQpXHUfpjTi`\OaJbjrOEBQnQuAxdEaMxQVFBD')
    order = (0,10,13,1,21,8,20,5,7,17,22,2,3)
    p = {i:{(i+1)%5,(i-1)%5} for i in range(5)}
    for tag,k,n in [(None,4,8),(5,5,13)]:
        p,stats = write_step(p,(0,1),tag,k,n)
        assert stats[-1] == 0
        assert all((j in p[i]) == (order[j] in g[order[i]]) for i,j in combinations(range(n),2))
    for k,sign in [(4,True),(5,False)]:
        assert not any(all((j in g[i])==sign for i,j in combinations(q,2)) for q in combinations(range(24),k))
    fixed = sum(1<<i for i in order[:8]); rest = sorted(set(range(24))-set(order[:8]))
    bad = [sum(1<<i for i in q) for q in combinations(range(24),4) if all(j not in g[i] for i,j in combinations(q,2))]
    forbidden = sorted({q & ~fixed for q in bad},key=int.bit_count)
    assert 0 not in forbidden
    counts = [0]*17; example = {}
    for n in range(17):
        for xs in combinations(rest,n):
            mask = sum(1<<i for i in xs)
            if not any(mask&f == f for f in forbidden):
                counts[n] += 1;example[n]=xs
    largest=max(example)
    print('fixed',order[:8],'valid by number of additions',counts,'largest addition',example[largest]);print('single-site exclusions',[f.bit_length()-1 for f in forbidden if f.bit_count()==1]);print('all excluded triples',[(v,next(q for q in combinations(order[:8],3) if all(j not in g[i] for i,j in combinations(q+(v,),2)))) for v in rest if 1<<v in forbidden])


if __name__=='__main__':run()
