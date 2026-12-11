"""Local [4,4] neighborhood on the other side of the completed seed.
Derive the three old first/second obligations from one arbitrary outsider.
"""
from itertools import combinations
from check_seed_copy_batch import build


def boundary(g,p):
    H=set(range(len(g)))-{p}-g[p]
    twins=[(i,j) for i,j in combinations(sorted(H),2) if g[i]&H==g[j]&H];(i,j),=twins
    # The terminal first neighborhood is saturated. Any entrant would miss
    # every member, including a blue four.
    assert all(len(g[p]&g[v])==4 for v in g[p])
    assert any(all(j not in g[a] for a,j in combinations(q,2)) for q in combinations(g[p],4))
    # The other side is a pentagon with one doubled position.
    reps=H-{j};assert len(reps)==5 and all(len(g[v]&reps)==2 for v in reps)
    assert i not in g[j] and g[i]&reps==g[j]&reps
    # Any further vertex misses p. If it misses the twins it enters their
    # common second neighborhood within H, a first-class clique of size <=3.
    K=H-{i,j}-g[i]-g[j];assert len(K)==2 and all(b in g[a] for a,b in combinations(K,2))
    banned=set.intersection(*(g[a] for a in K)) # old third vertices of first triangles on K
    return H,(i,j),K,banned

if __name__=='__main__':
    g,p,*_=build();H,t,K,b=boundary(g,p)
    print('outer set',sorted(H),'twin pair',t,'red edge',sorted(K),'cannot meet',sorted(b))
    # Demonstrate immediate legality, not extendibility, for each allowable
    # copy of an outer position. No branch of a constructor uses this test.
    for v,row in [(5,{0,1,3,7,9,10}),(11,{0,1,4,9,10,12})]:
        assert row&H==g[v]&H
        assert not any(all(j in g[i] for i,j in combinations(q,2)) for q in combinations(row,3))
        assert not any(all(j not in g[i] for i,j in combinations(q,2)) for q in combinations(set(range(len(g)))-row,4))
