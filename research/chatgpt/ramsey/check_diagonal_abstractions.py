"""Separate branch choice, edge capacity, and loss of the parent under reordering."""
from itertools import combinations
from check_frontier_diagonal_full_tour import state, up, cut, graph, select_band, lift
from check_pivot_reservation_write import select, chart_pins
from diagonal_return import parent, unmarked_parent


def images(g, fixed, old):
    # All automorphisms fixing the designated sites, with no use of their order.
    d={v:v for v in fixed}
    def extend():
        if len(d)==len(g):
            yield frozenset(d[v] for v in old);return
        free=set(g)-set(d.values())
        def options(i):
            return [j for j in free if len(g[i])==len(g[j]) and all((k in g[i])==(v in g[j]) for k,v in d.items())]
        _,i,opts=min((len(o),i,o) for i in set(g)-d.keys() for o in [options(i)])
        for j in opts:
            d[i]=j;yield from extend();del d[i]
    return set(extend())


def reordered_return(child, mark, tag, expected):
    # Change both the labels and the iteration order. Only the test knows the originals.
    names={v:'v'+str((11*v+7)%24) for v in child}
    def rename(g):
        return {names[v]:{names[w] for w in g[v]} for v in sorted(g,key=names.get)}
    live,m=unmarked_parent(rename(child));t=None
    assert live==rename(expected[0]) and m==tuple(names[v] for v in mark)
    for ref in expected[1:]:
        live,t=parent(live,m,t)
        assert live==rename(ref) and t==(names[tag] if len(ref)==8 else None)


def audit(m):
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    a=up(state(seed,m,None));b=up(a);c=up(b);g=list(graph(a).values())
    band=select_band(g,m,set(seed))
    for target in [(3,5),(4,4)]:
        h,_=lift(g,band,target)
        for k,y in zip(target,(True,False)):
            assert not any(all((j in h[i])==y for i,j in combinations(q,2)) for q in combinations(range(len(h)),k))
    h=list(graph(cut(c,20)).values());chart=select(h);p,q=chart.p,chart.q
    assert (p,q)==(18,19) and q in h[p] and len(h[p]&h[q])==1
    V,_=chart_pins(h,chart);assert len(V)-len(h)==4
    child=graph(c);assert len(child[p]&child[q])==4 and len(set(range(20,24))-child[q])==1
    reordered_return(child,m,a.tag,[graph(b),graph(a),seed])
    assert len(images(graph(a),set(m),set(seed)))==2
    # Transitive on vertices, then on the eight neighbors of the fixed tail.
    h=graph(b)
    assert len(images(h,set(),{m[0]}))==17
    assert len(images(h,{m[0]},{m[1]}))==8
    print(m,'two legal branches; four seats; unique 17, marked 8, tagged 5')

if __name__=='__main__':
    for i in range(5):
        for j in ((i-1)%5,(i+1)%5):audit((i,j))
