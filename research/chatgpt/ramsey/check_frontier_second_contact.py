"""Test one ordered cover rule for the second row. Keep the reference writers unchanged."""
from collections import Counter
from itertools import combinations
from check_frontier_diagonal_full_tour import state,graph,up
from check_frontier_local_writes import write_step
from frontier_first_contact import first_y_row


def largest_n_cliques(g,order):
    level=[()]
    for v in order:
        level.extend([q+(v,) for q in level if not g[v].intersection(q)])
    width=max(map(len,level))
    return [frozenset(q) for q in level if len(q)==width]


def trial():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};stats={}
    for i in seed:
        for j in sorted(seed[i]):
            m=i,j;five=state(seed,m,None);eight=up(five);peak=up(eight)
            child13,_=write_step(graph(eight),m,eight.tag,5,13)
            for s,t in [(five,graph(eight)),(eight,child13),(peak,graph(up(peak)))]:
                g=graph(s);old=s.sites;p=len(old);order=old+(p,);first=first_y_row(g,old,m)
                live={v:t[v]&set(order) for v in order};assert live[p]==first
                needs=largest_n_cliques(live,order)
                # Check these are the actual obstructions, not merely the largest cliques present.
                assert len(needs[0])==len(largest_n_cliques(g,old)[0])+1
                eligible=set(order)-first;row=eligible.copy()
                assert all(q&row for q in needs)
                for v in reversed(order):
                    if all(q&(row-{v}) for q in needs):row.discard(v)
                actual=t[p+1]&set(order);alts=[t[v]&set(order) for v in t if v>p]
                assert actual<=eligible and all(actual&q for q in needs)
                removable=sorted(v for v in actual if all((actual-{v})&q for q in needs))
                d=stats.setdefault(p,Counter());d['tested']+=1;d['exact']+=row==actual;d['any later row']+=row in alts;d['reference nonminimal']+=bool(removable)
                # Diagnostic only: count smallest legal covers, independent of deletion order.
                ymax=len(largest_n_cliques({v:set(old)-g[v]-{v} for v in old},old)[0])
                blocks=[set(q) for q in combinations(eligible,ymax) if all(v in live[u] for u,v in combinations(q,2))]
                for k in range(len(eligible)+1):
                    best=[set(q) for q in combinations(eligible,k) if all(set(q)&n for n in needs) and not any(b.issubset(q) for b in blocks)]
                    if best:break
                d['unique smallest legal = actual']+=best==[actual]
                if m==(0,1):print(p,'greedy',sorted(row),'actual',sorted(actual),'removable',removable,'minimum size/count',k,len(best))
    print(stats)

if __name__=='__main__':trial()
