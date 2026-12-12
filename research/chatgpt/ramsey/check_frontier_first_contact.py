"""Compare both first rows with the original writers, then substitute the reader in both tours."""
from frontier_first_contact import first_y_row
from check_frontier_full_tour import run as frontier_tour
from check_frontier_local_writes import write_step
from check_frontier_diagonal_full_tour import graph,state,up,run


def test():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for i in seed:
        for j in sorted(seed[i]):
            s=state(seed,(i,j),None)
            for stage in range(3):
                t=up(s)
                if stage!=1:
                    row=first_y_row(graph(s),s.sites,s.mark)
                    first=t.sites[len(s.sites)]
                    assert row==graph(t)[first]&set(s.sites)
                    assert up(s,first_y_row)==t
                if stage==1:
                    g=graph(s);row=first_y_row(g,s.sites,s.mark)
                    h,_=write_step(g,s.mark,s.tag,5,13);assert row==h[8]&set(g)
                    assert write_step(g,s.mark,s.tag,5,13,first_y=row)[0]==h
                s=t
    print('All 30 first rows and their completed writes match the original writers.')
    run(first_y_row);frontier_tour(first_y_row)

if __name__=='__main__':test()
