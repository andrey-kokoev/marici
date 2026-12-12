"""Read after each positive prefix, using only the current colored graph for the decision."""
from collections import Counter
from itertools import combinations
from frontier_row_capacity import capacity
from check_frontier_diagonal_full_tour import graph,state,up,write_step


def run():
    seed={v:{(v-1)%5,(v+1)%5} for v in range(5)};stats=Counter()
    for i in seed:
        for j in seed[i]:
            s=state(seed,(i,j),None);eight=up(s);peak=up(eight)
            h,_=write_step(graph(eight),eight.mark,eight.tag,5,13)
            for start,t,y,n in [(5,graph(eight),2,3),(8,h,2,4),(17,graph(up(peak)),3,4)]:
                for size in range(start+1,len(t)+1):
                    V=set(range(size));g={v:t[v]&V for v in V};decision,row,bounds=capacity(g)
                    assert bounds==(y,n); stats[start,size,decision]+=1
                    if row is not None:
                        assert not any(all(b in g[a] for a,b in combinations(q,2)) for q in combinations(row,y))
                        assert not any(all(b not in g[a] for a,b in combinations(q,2)) for q in combinations(V-row,n))
                    if size==start+3:assert decision==('stop' if start==5 else 'continue')
                    if decision=='stop':assert size==len(t)
    for z,count in sorted(stats.items()):print(*z,count)

if __name__=='__main__':run()
