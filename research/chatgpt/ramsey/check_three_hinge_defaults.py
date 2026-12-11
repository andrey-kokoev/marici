"""Bounds on the number of fixed default lists per three-hinge family (fixed pivot).
Only --build needs SAT. Verification checks lists and refutes each stored
one-list obstruction independently. Lists do not replace observed signs.
"""
import json,sys
from pathlib import Path
from itertools import combinations
from check_two_hinge_defaults import obligations,family
from check_free_cut_extensions import refute

FILE=Path(__file__).with_name('three_hinge_default_certificates.json')


def encode(rows):
    names=sorted({s for row in rows for _,ss in row for s in ss}); ids={s:i for i,s in enumerate(names,1)}
    return names,[[[(1 if c==1 else -1)*ids[s] for s in ss] for c,ss in row] for row in rows]


def build(rows):
    from pysat.solvers import Solver
    cs=sorted(set.union(*rows));names,blocks=encode([cs]);clauses=blocks[0];n=len(names)
    ts=list(range(n+1,n+1+len(cs)));core=[]
    with Solver(name='g4',bootstrap_with=[[-t]+cl for t,cl in zip(ts,clauses)]) as sol:
        if not sol.solve(assumptions=ts):
            cut=sol.get_core()
            for t in cut[:]:
                if not sol.solve(assumptions=[u for u in cut if u!=t]):cut.remove(t)
            core=[cs[t-n-1] for t in cut]
    names,blocks=encode([sorted(r) for r in rows])
    for lists in range(1+bool(core),len(rows)+1):
        with Solver(name='g4') as sol:
            for i,block in enumerate(blocks):
                choices=[lists*n+i*lists+j+1 for j in range(lists)];sol.add_clause(choices)
                for j,choice in enumerate(choices):
                    for cl in block:sol.add_clause([-choice]+[(u+j*n if u>0 else u-j*n) for u in cl])
            if sol.solve():model=set(sol.get_model());break
    else:raise AssertionError('no cover')
    return {'positive':[[s for i,s in enumerate(names,1) if i+j*n in model] for j in range(lists)],'core':core}


def main(building):
    data={} if building else json.loads(FILE.read_text())
    for hs in combinations(range(4),3):
        key=''.join(map(str,hs));rows=[obligations(hs,[r]) for r in family(hs)]
        if building:data[key]=build(rows)
        cert=data[key];lists=list(map(set,cert['positive']));core={(c,tuple(ss)) for c,ss in cert['core']}
        assert len(lists)>=1+bool(core)
        if core:
            assert core<=set.union(*rows);_,(cl,)=encode([core]);assert refute(cl)
        assert all(any(all(any((s in pos)==(c==1) for s in ss) for c,ss in row) for pos in lists) for row in rows)
        print(key,'verified bounds',1+bool(core),len(lists),'core size',len(core),flush=True)
    if building:FILE.write_text(json.dumps(data,indent=1)+'\n')

if __name__=='__main__':main('--build' in sys.argv)
