"""Uniform two-hinge construction. Positive defaults name pairs of site
histories; all other defaults are negative. Observations take precedence.
--build finds short lists; verification needs no SAT solver.
"""
import json,sys
from itertools import combinations
from pathlib import Path
from check_hinge_pivots import family

FILE=Path(__file__).with_name('two_hinge_positive_defaults.json')


def obligations(hs,rows=None):
    out=set(); h,a=next(z for z in ((0,4),(3,1),(1,4),(2,1)) if z[0] in hs)
    for row,n,idx in family(hs) if rows is None else rows:
        edges=list(combinations(range(n),2)); names=list('PQRSN')+['']*(n-5)
        # Name a site by its first history, even when two images coincide.
        for b in hs:
            for j,s in enumerate('PQRSN'):
                ei=idx[0,j,b]
                if ei is not None:
                    v=edges[ei][1];names[v]=names[v] or 'rdtl'[b]+s
        assert all(names) and len(set(names))==n
        pivot=idx[a,a,h];assert pivot is not None and row[pivot]==0
        table={e:(row[i],i,'/'.join(sorted((names[e[0]],names[e[1]])))) for i,e in enumerate(edges)}
        for f in combinations(range(n),4):
            signs=[table[e] for e in combinations(f,2) if table[e][1]!=pivot]
            for c in (1,2):
                if any(v==c for v,_,_ in signs):continue
                keys=tuple(sorted(key for v,_,key in signs if v==0));assert keys
                out.add((c,keys))
    return out


def build(cons):
    from pysat.formula import WCNF
    from pysat.examples.rc2 import RC2
    names=sorted({s for _,ss in cons for s in ss});ids={s:i for i,s in enumerate(names,1)}
    f=WCNF()
    for c,ss in sorted(cons):f.append([(1 if c==1 else -1)*ids[s] for s in ss])
    for i in ids.values():f.append([-i],weight=1)
    with RC2(f) as solver:m=solver.compute()
    assert m is not None
    return [s for s in names if ids[s] in m]


def main(building):
    data={} if building else json.loads(FILE.read_text())
    by={}
    for hs in combinations(range(4),2):
        key=''.join(map(str,hs));cs=obligations(hs);by[key]=cs
        if building:data[key]=build(cs)
        pos=set(data[key]);assert all(any((s in pos)==(c==1) for s in ss) for c,ss in cs)
        print(key,sorted(pos),flush=True)
    # A uniform default for N/dP would have to take both signs. Each
    # obligation requires at least one of the named defaults to have sign c.
    assert {(1,('dN/rP',)),(1,('dN/rN',)),(2,('dN/rN','dN/rP','dP/rN')),
            (1,('N/dP','dP/rN'))} <= by['01']
    assert (2,('N/dP',)) in by['12']
    if building:FILE.write_text(json.dumps(data,indent=1)+'\n')

if __name__=='__main__':main('--build' in sys.argv)
