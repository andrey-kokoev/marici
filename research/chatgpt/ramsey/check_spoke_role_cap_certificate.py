"""Read two partial X patterns from the retained order-19 finish chart.
Check necessary constraints only: each pair of the three proposed new rows
must work on the old 28. Do NOT forbid any five with all three new rows.
No new row enumeration; missing old edge then gives a single explicit five."""
from itertools import combinations as K
from pysat.solvers import Solver
from pysat.card import CardEnc
from check_finish_seat_necessity import parent,select
from check_release_shadow_triangles import run

def roles():
    old=parent((3,5));chart=select(old);p,q=chart.p,chart.q;cover,=dict(chart.covers);early,later=chart.copies
    pair=old[q]-old[p]-old[cover]-{p,q,cover};both,=pair&old[early]&old[later];other,=pair-{both};common,=old[p]&old[q]&old[early];return p,q,both,other,common

def audit():
    p,q,t,u,h=roles();g=run((3,5),False);F=set.intersection(*g[24:]);N=(28,29,30);cs=[];v={e:i for i,e in enumerate((e for e in K(range(31),2) if e[-1]>=28),1)}
    for size in (1,2):
        for olds in K(range(28),5-size):
            for b in (False,True):
                if not all((j in g[i])==b for i,j in K(olds,2)):continue
                for ns in K(N,size):cs.append([v[e]*(-1 if b else 1) for e in K(olds+ns,2) if e[-1]>=28])
    cs+=CardEnc.atmost([-v[i,28] for i in F],6,top_id=max(v.values())).clauses
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        for meet,miss in [({t},{q}),({u,h},{p,q})]:
            a=[v[i,28] for i in meet]+[-v[i,28] for i in miss];assert s.solve(assumptions=a)
            forced=[e for e in K(N,2) if not s.solve(assumptions=a+[v[e]])];oldmiss=[i for i in range(28) if all(not s.solve(assumptions=a+[v[i,j]]) for j in N)];edges=[e for e in K(oldmiss,2) if e[1] not in g[e[0]]];print('meet',sorted(meet),'miss',sorted(miss),'forced mutual seconds',forced,'common missed old seconds',edges,flush=True);assert len(forced)==3 and (26,27) in edges
if __name__=='__main__':
    audit()
    # Separate accounting on order-29 rows (not needed by the cap proof).
    from check_spoke_five_release_records import enum
    g=run((3,5),False);F=set.intersection(*g[24:]);X=enum(g,F,6,[]);p,q,t,u,h=roles();a={x for x in X if t in x and q not in x};b={x for x in X if {u,h}<=x and not x&{p,q}};print('first/second/both/distinct',len(a),len(b),len(a&b),len(a|b));assert len(a|b)==14
