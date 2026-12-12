"""Isolate the single added old N-four obligation that blocks the separator triangle."""
from check_separator_clique_proof import clauses,proof,combinations,graph,state,up
from check_fourth_contact_seats import predict
from frontier_first_contact import marked_prefix
from pysat.solvers import Solver


def run():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for tail in seed:
        for head in sorted(seed[tail]):
            mark=tail,head;h=graph(up(up(up(state(seed,mark,None)))));order=tuple(range(20));live={v:h[v]&set(order) for v in order};flip,sep=predict(live,order,mark)
            old=order[:-3];g={v:live[v]&set(old) for v in old};cycle,band=marked_prefix(g,old,mark)
            b,=(g[tail]&cycle)-{head};a,=(g[b]&cycle)-{tail};x,=(g[a]&g[tail]&band)-{b}
            q={b,x,flip,20};V=set(range(21));before=[h[v]&V for v in range(21)];e,c=clauses(before)
            assert all((j in before[i])==({i,j}=={flip,20}) for i,j in combinations(sorted(q),2))
            before[flip].remove(20);before[20].remove(flip);_,d=clauses(before);common=list(set(c)&set(d));triangle={e[sep,21],e[sep,22],e[21,22]}
            hits=[tuple(e[v,n] for v in sorted(q)) for n in (21,22)];assert all(cl in d and cl not in c for cl in hits)
            # Count how many new sites can meet Q under constraints shared by both graphs.
            with Solver(bootstrap_with=common) as s:
                assert s.solve(assumptions=list(triangle))
                possible={v for v in q if s.solve(assumptions=list(triangle)+[e[v,21]])}
                print('possible single hits',sorted(possible))
                for cl in hits:s.add_clause(cl)
                assert not s.solve(assumptions=list(triangle))
            print(mark,'N four',sorted(q),'separator',sep,'proof depth/leaves',proof(common+hits,triangle))

if __name__=='__main__':run()
