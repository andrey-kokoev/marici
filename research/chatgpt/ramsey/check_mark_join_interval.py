"""Intersect the isolated pair's join with the fixed directed mark, using exact arithmetic."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations
from check_mark_length_completion import setup,V,Solver
from check_mark_power_difference import records


def sub(p,q):return tuple(a-b for a,b in zip(p,q))
def det(a,b):return a[0]*b[1]-a[1]*b[0]


def meet(u,v,p,q):
    d=sub(v,u);m=sub(q,p);den=det(m,d);num=det(sub(u,p),d)
    if not den:return ('parallel' if num else 'coincident'),None
    t=F(num,den)
    return ('endpoint' if t in (0,1) else 'inside' if 0<t<1 else 'outside'),t


if __name__=='__main__':
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)}
    obs={e:meet(*e,*V[:2]) for e in ids};assert all(val==meet(*e[::-1],*V[:2]) for e,val in obs.items())
    clauses=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    counts=Counter();tables=[defaultdict(dict) for _ in range(3)]
    for e,(kind,t) in obs.items():
        b=ids[e] in model;counts[kind,b]+=1
        for tab,k in zip(tables,[(kind,t),(kind,t,records(*e,*V[:2])[-1]),(kind,t,sub(e[1],e[0]))]):
            tab[k].setdefault(b,e)
    print(counts);print('correct',sum(n for (k,b),n in counts.items() if (k=='inside')==b))
    for tab in tables:
        mixed=[(k,g) for k,g in tab.items() if len(g)==2];print(len(tab),'records',len(mixed),'mixed; first interior',next((i for i in mixed if i[0][0]=='inside'),None));print('sample',mixed[:1])
