"""Exact plane join/meet insertion and backward support selection.
Run with python-sat. No output graph or Paley labels are input.
"""
from itertools import combinations
from math import gcd
from pysat.solvers import Solver


def cross(p,q):
    a,b,c=p; x,y,z=q
    v=(b*z-c*y,c*x-a*z,a*y-b*x)
    d=gcd(*v)
    if not d: return None
    if next(t for t in reversed(v) if t)<0: d=-d
    return tuple(t//d for t in v)


def lines(v):
    return {cross(p,q) for p,q in combinations(v,2)}


def on(l,p): return sum(x*y for x,y in zip(l,p))==0


def candidates(v):
    ls=lines(v)
    full={l for l in ls if sum(on(l,p) for p in v)==3}
    # Meet two existing unsaturated lines. Reject ideal or blocked meets.
    pts={cross(l,m) for l,m in combinations(ls-full,2)}-set(v)
    return sorted((p for p in pts if p[2] and not any(on(l,p) for l in full)),
                  key=lambda p:(max(map(abs,p)),p))


def test(v):
    variables={l:i for i,l in enumerate(sorted(lines(v)),1)}
    var=lambda p,q:variables[cross(p,q)]
    clauses=[]
    for i,j in combinations(range(5),2):
        k=var(v[i],v[j]); clauses.append([k if j-i in (1,4) else -k])
    for four in combinations(v,4):
        row={var(a,b) for a,b in combinations(four,2)}
        clauses.extend([list(row),[-k for k in row]])
    with Solver(name='g4',bootstrap_with=clauses) as s:
        if not s.solve(): return False
        selected=set(s.get_model())
    assert all(0 < sum(var(a,b) in selected for a,b in combinations(four,2)) < 6
               for four in combinations(v,4))
    return True


if __name__=='__main__':
    v=[(-1,0,1),(1,0,1),(1,1,1),(0,2,1),(-1,2,1)]
    while True:
        assert all(sum(on(l,p) for p in v)<=3 for l in lines(v))
        ok=test(v)
        print(len(v),v[-1], 'SAT' if ok else 'UNSAT',flush=True)
        if not ok or len(v)==17: break
        opts=candidates(v)
        # SAT may change support choices outside the original five sites.
        for n,p in enumerate(opts,1):
            if test(v+[p]):
                print('accepted candidate',n,'of',len(opts),flush=True)
                v.append(p);break
        else:
            print('no feasible meet among',len(opts),'candidates');break
