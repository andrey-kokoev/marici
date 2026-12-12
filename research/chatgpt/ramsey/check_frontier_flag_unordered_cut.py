"""Enumerate candidate parent supports from the unordered child, directed mark and tag."""
from itertools import combinations
from collections import Counter
from check_frontier_flag_marked_return import state,push,write_step
from check_square_frontier_chain import inverse


def cuts(g,mark,tag):
    # A subset of a legal [4,5] graph already has no independent five.
    # Add sites in scan order to enumerate subsets once, never to select a winner.
    fixed=frozenset((*mark,tag));rest=list(set(g)-fixed)
    def safe(v,s):return not any(w in g[u] for u,w in combinations(s & g[v],2))
    def visit(s,choices):
        if len(s)==13:yield s;return
        for j,v in enumerate(choices):
            if len(s)+len(choices)-j<13:break
            if safe(v,s):yield from visit(s|{v},choices[j+1:])
    if all(safe(v,fixed-{v}) for v in fixed):yield from visit(fixed,rest)


def graph(s):
    g={v:set() for v in s.sites}
    for u,v in s.yes:g[u].add(v);g[v].add(u)
    return g


def select(g,mark,tag):
    a,b=cuts(g,mark,tag)
    best,=[s for s,t in [(a,b),(b,a)] if len(s-t)==2 and len({len(g[v]) for v in s-t})==1]
    return best


def run():
    seed={i:{(i+1)%5,(i-1)%5} for i in range(5)};counts=Counter()
    for i in seed:
        for j in sorted(seed[i]):
            m=(i,j);p,_=write_step(seed,m,None,4,8);p,_=write_step(p,m,5,5,13)
            s=state(p,m,5);t=push(s);g=graph(t)
            answers=list(cuts(g,m,t.tag));assert frozenset(s.sites) in answers
            valid=[]
            for a in answers:
                parent={v:g[v]&a for v in a}
                if len(list(inverse(parent,m,t.tag,5,8)))==1:valid.append(a)
            assert frozenset(s.sites) in valid
            assert len(valid)==len(answers)==2 and select(g,m,t.tag)==set(p)
            f=lambda v:(5*v+7)%24
            h={f(v):{f(w) for w in ns} for v,ns in reversed(list(g.items()))}
            assert select(h,tuple(map(f,m)),f(t.tag))==set(map(f,p))
            counts[len(answers),len(valid)]+=1
            print(m,'supports',len(answers),'with unique frontier cut',len(valid),'difference',[(sorted(set(s.sites)-a),sorted(a-set(s.sites))) for a in answers if a!=set(s.sites)])
    print(counts)

if __name__=='__main__':run()
