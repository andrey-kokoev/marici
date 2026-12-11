"""Transport through consecutive fixed supports while the ordered mark stays live.
Requires python-sat for the separate completion audit, not for transport.
"""
from itertools import combinations
from check_unmarked_support_reflections import V, axes, image, pair, Solver


def paint(c,live,colors):
    for i,j in combinations(range(5),2):
        if c[i] in live and c[j] in live:
            e=pair(c[i],c[j]); red=j-i in (1,4)
            assert colors.setdefault(e,red)==red


def construct():
    copies=[V]+[tuple(image(p,l) for p in V) for l in axes]
    live=sorted({p for c in copies for p in c}); colors={}
    for c in copies:paint(c,live,colors)
    base=colors.copy()
    for i,c in enumerate(copies[1:]):
        for l in axes[i+1:]:
            c=tuple(image(p,l) for p in c)
            if c[0] not in live or c[1] not in live:break
            paint(c,live,colors)
    return live,base,colors


def audit(live,base,colors):
    e={p:i+1 for i,p in enumerate(combinations(live,2))}
    pin=lambda k,v:e[k] if v else -e[k]
    clauses=[[pin(k,v)] for k,v in base.items()]
    for f in combinations(live,4):
        r=[e[p] for p in combinations(f,2)];clauses.extend((r,[-x for x in r]))
    required={pin(k,v) for k,v in colors.items()}
    n=keep=0
    with Solver(name='cadical195',bootstrap_with=clauses) as solver:
        for model in solver.enum_models():
            n+=1;keep+=required.issubset(model)
    return n,keep


if __name__=='__main__':
    live,base,colors=construct()
    print('new colors:',colors.items()-base.items())
    n,keep=audit(live,base,colors)
    print('fixed pairs:',len(base),'->',len(colors),'completions:',n,'->',keep)
    assert (len(colors),n,keep)==(48,12,4)
