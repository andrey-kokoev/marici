"""Which mark-contact facts already follow on the seed, band, and cover?"""
from itertools import combinations
from check_frontier_diagonal_full_tour import graph,state,up
from check_frontier_second_row_tour import updated
from frontier_third_contact import third_y_row


def run(mark):
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};s=up(up(state(seed,mark,None)));g=graph(s)
    for i,row in enumerate(updated(s,third_y_row),17):
        for v in row:g[v].add(i)
        g[i]=set(row)
    cover,=(v for v in range(8,17) if {5,6,7}<=g[v]);a,b=mark
    common=g[a]&g[b];assert len(common)==4 and not any(j in g[i] for i,j in combinations(common,2))
    assert b in g[a]
    # A disjoint Y triangle increases the largest N clique by exactly one.
    old=set(range(8))|{cover}
    assert not any(all(j not in g[i] for i,j in combinations(t,2)) for t in combinations(old,4))
    assert not any(all(j in g[i] for i,j in combinations(t,2)) for t in combinations(old,4))
    print(mark,'cover',cover,'common',sorted(common),'band plus cover admits three neither rows')

if __name__=='__main__':
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):run((i,j))
