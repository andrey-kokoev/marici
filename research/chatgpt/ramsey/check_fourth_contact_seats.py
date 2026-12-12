"""Predict the separator before the fourth write; independently check all pairs after the flip."""
from itertools import combinations,combinations_with_replacement
from collections import Counter
from check_frontier_diagonal_full_tour import graph,state,up
from check_parent_miss_capacity import solve_n


from frontier_first_contact import marked_prefix


def predict(live,order,mark):
    old=order[:-3];first=order[-3];V=set(old);g={v:live[v]&V for v in old}
    _,band=marked_prefix(g,old,mark);miss=V-band-live[first];tail=mark[0]
    separator,=miss&g[tail];flip,=miss-g[tail]
    return flip,separator


def audit(h,mark):
    order=tuple(range(20));flip,pred=predict({v:h[v]&set(order) for v in order},order,mark)
    V=set(range(21));g=[h[i]&V for i in range(21)];g[flip].remove(20);g[20].remove(flip)
    solver,var,_=solve_n(g,1);rows=[]
    with solver:
        while solver.solve():
            m=set(solver.get_model());r={v for v in V if var[v,21] in m};rows.append(r)
            solver.add_clause([var[v,21]*(-1 if v in r else 1) for v in V])
    E=[set(q) for q in combinations(V,2) if q[1] in g[q[0]]];T=[set(q) for q in combinations(V,3) if all(j not in g[i] for i,j in combinations(q,2))];adj=[set() for _ in rows];counts=Counter();common_diff=V.copy()
    for i,j in combinations_with_replacement(range(len(rows)),2):
        r,s=rows[i],rows[j];y=not any(e<=r&s for e in E);n=not any(t<=V-r-s for t in T)
        if y or n:adj[i].add(j);adj[j].add(i);counts[y,n]+=1;common_diff &= r^s
    triangles=sum(1 for i,ns in enumerate(adj) for j in ns if i<=j for k in ns&adj[j] if j<=k)
    print(mark,'flip',flip,'predicted',pred,'actual',sorted(common_diff),'rows',len(rows),'pairs',sum(counts.values()))
    assert common_diff=={pred} and triangles==0 and sum(counts.values())>0
    assert all(i not in ns for i,ns in enumerate(adj))

def run():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for i in seed:
        for j in sorted(seed[i]):audit(graph(up(up(up(state(seed,(i,j),None))))),(i,j))

if __name__=='__main__':run()
