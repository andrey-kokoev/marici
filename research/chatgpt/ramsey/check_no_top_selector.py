"""No top mirror: three necessary lists, selected by marked-length tests.
Verification uses exact algebra, raw obligations, and small unsatisfiable cores.
Only --build (to shrink those cores) uses a SAT solver.
"""
import json,sys
from pathlib import Path
from itertools import combinations
from check_three_hinge_defaults import FILE,encode,obligations,family,refute

CORE=Path(__file__).with_name('no_top_incompatibility.json')
HS=(0,1,3)


def selector(p,g):
    P,Q,R,S,N=p
    def unit(x,y):return sum((a[0]-b[0])**2 for a,b in zip(x,y))==Q[0][0]**2
    if unit(g(0,S),g(1,Q)):return 2
    if unit(g(0,P),g(1,P)) or unit(g(0,S),g(1,N)):return 1
    return 0


def shrink(cs):
    from pysat.solvers import Solver
    rows=sorted(cs);names,(cl,)=encode([rows]);ts=list(range(len(names)+1,len(names)+1+len(rows)))
    with Solver(name='g4',bootstrap_with=[[-s]+r for s,r in zip(ts,cl)]) as sol:
        assert not sol.solve(assumptions=ts);core=sol.get_core()
        for i in core[:]:
            if not sol.solve(assumptions=[j for j in core if j!=i]):core.remove(i)
        return [rows[i-ts[0]] for i in core]


def check(building):
    lists=list(map(set,json.loads(FILE.read_text())['013']['positive']))
    def tag(p,g):
        k=2-p[2][1][0];one=k**0;z=p[0][0][0]
        eqs=(4*k-7*one,k*k-16*k+9*one,9*k*k-16*k+one)
        return selector(p,g),tuple(i for i,v in enumerate(eqs) if v==z)
    special={}
    for (i,labels),row in family(HS,tag=tag):
        cs=obligations(HS,[row]); pos=lists[i]
        assert all(any((s in pos)==(c==1) for s in ss) for c,ss in cs)
        for l in labels:special[l]=cs
    assert set(special)=={0,1,2}
    cores={} if building else json.loads(CORE.read_text())
    for i,j in combinations(range(3),2):
        key=f'{i}{j}';union=special[i]|special[j]
        if building:cores[key]=shrink(union)
        core={(c,tuple(ss)) for c,ss in cores[key]};assert core<=union
        _,(cl,)=encode([core]);assert refute(cl)
    if building:CORE.write_text(json.dumps(cores,indent=1)+'\n')
    print('All cuts covered; three pairwise incompatible cut classes verified.')

if __name__=='__main__':check('--build' in sys.argv)
