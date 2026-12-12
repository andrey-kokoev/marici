"""Compare fourth-row reader and test whether completion forces repeating the previous path."""
from itertools import combinations
from pysat.solvers import Solver
from frontier_fourth_contact import fourth_y_row
from check_frontier_fourth_path import pending
from check_frontier_diagonal_full_tour import graph,state,up,write_step
from check_frontier_second_row_tour import updated
from frontier_third_contact import third_y_row


def run():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for i in seed:
        for j in seed[i]:
            m=i,j;e=up(state(seed,m,None));peak=up(e)
            for s,h,k in [(e,write_step(graph(e),m,e.tag,5,13)[0],3),(peak,graph(up(peak)),4)]:
                n=len(s.sites);g=graph(s);u=n+3;order=tuple(range(u));V=set(order)
                for z,row in enumerate(updated(s,third_y_row),n):
                    for v in row:g[v].add(z)
                    g[z]=set(row)
                row=fourth_y_row(g,order,m);assert row==h[u]&V
                _,closes,_,_,_=pending(g,order,m);path,=closes(g[u-1]);a,_,b=path
                repeat={a,b}<=row;assert repeat==(u-2 in g[u-1])
                # Fix old graph and fourth-to-entrant links only. No reference tail pins.
                edges={e:l for l,e in enumerate((e for e in combinations(range(len(h)),2) if e[1]>=u),1)};cs=[]
                for size,col in [(k,True),(5,False)]:
                    for q in combinations(range(len(h)),size):
                        es=list(combinations(q,2))
                        if all((y in g[x])==col for x,y in es if y<u):cs.append([(-1 if col else 1)*edges[t] for t in es if t in edges])
                pins=[edges[v,u]*(1 if v in row else -1) for v in range(n,u)]
                with Solver(bootstrap_with=cs) as sol:
                    yes=sol.solve(assumptions=pins+[edges[a,u],edges[b,u]])
                    no=any(sol.solve(assumptions=pins+[-edges[v,u]]) for v in (a,b))
                print(m,n,'repeat?',repeat,'completion permits repeat/fail to repeat',yes,no)
                assert (yes,no)==(repeat,True)
                if repeat:
                    from check_pivot_reservation_write import select,write_chart
                    src=[g[v] for v in order];_,matrix,_=write_chart(src,select(src),first_row=row)
                    assert all(color==(y in h[x]) for (x,y),color in matrix.items())
                else:
                    child,_=write_step(graph(s),m,s.tag,5,13,first_y=g[n]&set(range(n)),second_y=g[n+1]&set(range(n+1)),third_y=g[n+2]&set(range(n+2)),fourth_y=row)
                    assert child==h

if __name__=='__main__':run()
