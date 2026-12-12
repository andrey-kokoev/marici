"""Two full ordered marked graph tours for each of the ten directed pentagon marks."""
from check_frontier_flag_marked_return import state,push,pull,write_step,inverse
from check_frontier_flag_unordered_cut import graph
from itertools import combinations


def run(first_contact=None):
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for i in seed:
        for j in seed[i]:
            s=state(seed,(i,j),None);seen={}
            def visit(s):
                n=len(s.sites);assert seen.setdefault(n,s)==s
                k,l={5:(3,3),8:(3,4),13:(3,5),24:(4,5)}[n]
                for size,b in [(k,True),(l,False)]:
                    assert not any(all((z in s.yes)==b for z in combinations(q,2)) for q in combinations(s.sites,size))
            visit(s)
            for _ in range(2):
                for k,n in [(4,8),(5,13)]:
                    row=None if first_contact is None else first_contact(graph(s),s.sites,s.mark)
                    g,stats=write_step(graph(s),s.mark,s.tag,k,n,first_y=row);assert not stats[-1]
                    s=state(g,s.mark,5 if s.tag is None else s.tag);visit(s)
                s=push(s);visit(s);s=pull(s);visit(s)
                for k,n in [(5,8),(4,5)]:
                    (g,t),=inverse(graph(s),s.mark,s.tag,k,n);assert set(g)==set(range(n))
                    s=state(g,s.mark,t);visit(s)
    print('Ten marks, two complete tours each; all intermediate states and audits passed.')

if __name__=='__main__':run()
