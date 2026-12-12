"""Find all minimal added-site sets sufficient for either corner implication on the fixed band frame."""
from itertools import combinations
from pysat.solvers import Solver
from check_separator_corner import predict,graph,state,up,marked_prefix,clauses


def signatures(mark):
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};tail,head=mark
    h=graph(up(up(up(state(seed,mark,None)))));order=tuple(range(20));live={v:h[v]&set(order) for v in order};flip,sep=predict(live,order,mark)
    old=order[:-3];g={v:live[v]&set(old) for v in old};cycle,band=marked_prefix(g,old,mark);b,=(g[tail]&cycle)-{head};a,=(g[b]&cycle)-{tail};x,=(g[a]&g[tail]&band)-{b};tip,=(g[head]&cycle)-{tail}
    y,=(g[b]&band)-cycle;z,=band-cycle-{x,y};frame=[tail,head,tip,a,b,z,x,y];outside=set(old)-band-{flip,sep}
    name={v:tuple(k for k,w in enumerate(frame) if w in g[v]) for v in outside};assert len(set(name.values()))==len(outside)
    V=set(range(21));base=[h[v]&V for v in range(21)];e,prior=clauses(base);base[flip].remove(20);base[20].remove(flip);_,after=clauses(base)
    gate={v:max(e.values())+i for i,v in enumerate(sorted(outside),1)};rev={i:t for t,i in e.items()};cs=[list(c)+[-gate[v] for v in {rev[abs(l)][0] for l in c}&outside] for c in set(prior)&set(after)]
    triangle=[e[sep,21],e[sep,22],e[21,22],-e[x,21]];mins=[[],[],[]]
    with Solver(bootstrap_with=cs) as s:
        for k in range(len(outside)+1):
            for sub in combinations(sorted(outside),k):
                pins=triangle+[i if v in sub else -i for v,i in gate.items()];bits=[not s.solve(assumptions=pins+[e[v,21]]) for v in (b,20)]
                for idx,ok in enumerate(bits+[all(bits)]):
                    if ok and not any(r<=set(sub) for r in mins[idx]):mins[idx].append(frozenset(sub))
    selected=frozenset(v for v in outside if y in g[v] and not band-cycle<=g[v])
    assert mins[0]==mins[1]==mins[2] and [r for r in mins[2] if len(r)<=4]==[selected] and len(selected)==4
    if mark==(0,1):print('minimal supports (middle, entrant, both)',mins,'names',name)
    return [{frozenset(name[v] for v in sub) for sub in rows} for rows in mins]


def run():
    ref=signatures((0,1))
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):assert signatures((i,j))==ref
    print('All ten marks agree.')

if __name__=='__main__':run()
