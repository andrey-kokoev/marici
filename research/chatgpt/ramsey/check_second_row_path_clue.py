"""Compare old path predicates with the three reached second rows; diagnostic, not a writer."""
from check_frontier_diagonal_full_tour import graph,state,up,write_step
from check_shared_seed_path_write import choose
from check_square_frontier_chain import frontier,pent_turn


def run():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for i in seed:
        for j in sorted(seed[i]):
            m=i,j;e=up(state(seed,m,None));g=graph(e);h,_=write_step(g,m,e.tag,5,13)
            a,_,tail=pent_turn(seed,m);assert tail==i and g[6]&set(range(6))=={a,i,5}
            u,_,w=sorted(frontier(g,m,e.tag))[0];assert {u,w,8}<=h[9]
            child=graph(up(up(e)));actual=child[18]&set(range(18))
            assert actual==set(seed)-{a}
            live=[child[v]&set(range(18)) for v in range(18)]
            _,nearest,table,dist=choose(live,set(seed),i,False)
            assert nearest==i and {v for v,_,counts in table if counts==(0,0)}=={a,i} and dist[a]==2
    print('Ten marks: lower path closure; upper row omits the non-tail seed-path endpoint, not the nearest legal omission.')

if __name__=='__main__':run()
