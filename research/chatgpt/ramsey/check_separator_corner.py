"""Check whether meeting the four-site set requires meeting its square corner."""
from check_separator_one_clique import predict,graph,state,up,marked_prefix,clauses
from check_separator_clique_proof import reduce


def refute(cs,facts):
    # Unit propagation plus repeated one-edge tests. Never enumerate whole rows.
    rs=reduce(cs,facts);rounds=0
    while rs is not None:
        forced={-lit for lit in {l for c in rs for l in c} if reduce(rs,{lit}) is None}
        if not forced:return None
        rounds+=1
        if any(-v in forced for v in forced):break
        rs=reduce(rs,forced)
    return rounds


def run():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for tail in seed:
        for head in sorted(seed[tail]):
            mark=tail,head;h=graph(up(up(up(state(seed,mark,None)))));order=tuple(range(20));live={v:h[v]&set(order) for v in order};flip,sep=predict(live,order,mark)
            old=order[:-3];g={v:live[v]&set(old) for v in old};cycle,band=marked_prefix(g,old,mark);b,=(g[tail]&cycle)-{head};a,=(g[b]&cycle)-{tail};x,=(g[a]&g[tail]&band)-{b}
            V=set(range(21));before=[h[v]&V for v in range(21)];e,c=clauses(before);before[flip].remove(20);before[20].remove(flip);_,d=clauses(before);cs=set(c)&set(d)
            assert sep in g[x];triangle={e[sep,21],e[sep,22],e[21,22]}
            # Check one new site only; the other is interchangeable.
            depths=[refute(cs,triangle|{e[v,21],-e[x,21]}) for v in (b,flip,20)]
            assert depths==[1,0,1]
            from separator_resolution import refute as resolve
            from pysat.solvers import Solver
            local=band|{flip,sep,17,18,19,20,21,22}
            # Rebuild the induced graphs: even discarded old-old edges can matter to a clause.
            keep=sorted(local-{21,22});idx={v:k for k,v in enumerate(keep)}
            sub=[{idx[w] for w in before[v] if w in idx} for v in keep];ee,after=clauses(sub)
            sub[idx[flip]].add(idx[20]);sub[idx[20]].add(idx[flip]);_,prior=clauses(sub)
            n=len(sub);tt=[ee[idx[sep],n],ee[idx[sep],n+1],ee[n,n+1],-ee[idx[x],n]]
            with Solver(bootstrap_with=prior) as sol:
                local_ok=[sol.solve(assumptions=tt+[ee[idx[v],n]]) for v in (b,20)]
            widths=[resolve(cs,triangle|{e[v,21],-e[x,21]}) for v in (b,20)]
            assert local_ok==[True,True] and all(w is not None for w in widths)
            print(mark,'resolution rounds',list(map(len,widths)),'local alternatives',local_ok)

if __name__=='__main__':run()
