"""Run the older flag entry on the reached frontier 13. Decode the flags; do not pass saved stages."""
from itertools import combinations
from check_frontier_local_writes import write_step
from check_square_frontier_chain import inverse
from check_flag_square_entry import extend_source


def run():
    seed={i:{(i+1)%5,(i-1)%5} for i in range(5)}
    for i in seed:
        for j in sorted(seed[i]):
            m=i,j;g=seed;tag=None
            for k,n in [(4,8),(5,13)]:
                g,stats=write_step(g,m,tag,k,n);assert stats[-1]==0
                tag=5
            (eight,t),=inverse(g,m,tag,5,8)
            (five,_),=inverse(eight,m,t,4,5)
            _,matrix,_=extend_source([g[v] for v in range(13)],set(five),set(eight),(3,5))
            assert set(matrix)==set(combinations(range(24),2))
            assert all(matrix[u,v]==(v in g[u]) for u,v in combinations(g,2))
            for k,b in [(4,True),(5,False)]:
                assert not any(all(matrix[z]==b for z in combinations(q,2)) for q in combinations(range(24),k))
    print('All ten reached marks: decoded both stages; flag writer kept 78 old colors and passed [4,5].')

if __name__=='__main__':run()
