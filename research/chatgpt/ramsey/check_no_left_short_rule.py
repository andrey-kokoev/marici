"""Compress the two-preview policy into small decision trees per named pair.
Only synthesis needs SAT. Leaves assign a sign only if no observation exists.
"""
import json,sys
from pathlib import Path
from itertools import combinations
from check_no_left_preview import prepare

NAMES='P Q R S N gP gQ gR gS gN dP dQ dR dS dN tP tQ tR tS tN'.split()
FILE=Path(__file__).with_name('no_left_short_rule.json')

def contexts(rows):
    by={};cs=[]
    for bits,clauses in rows:
        cache={}
        for c,keys in clauses:
            clause=[]
            for key in keys:
                if key not in cache:
                    (names,r),a=key;e=NAMES[names[a]]+'/'+NAMES[names[-1]];f=set()
                    if bits[125]:f.add('A')
                    if bits[149]:f.add('B')
                    for x in names:f.add('site '+NAMES[x])
                    for (x,y),v in zip(combinations(names,2),r):
                        if v:f.add(('+' if v==1 else '-')+NAMES[x]+'/'+NAMES[y])
                    f=frozenset(f);by.setdefault(e,set()).add(f);cache[key]=e,f
                clause.append(cache[key])
            cs.append((c,clause))
    return by,cs


def fit(by,cs):
    from pysat.solvers import Solver
    ds={};n=0
    for e,fs in by.items():
        for f in sorted(fs,key=lambda f:sorted(f)):
            n+=1;ds[e,f]=n
    clauses=[[ds[z] if c==1 else -ds[z] for z in q] for c,q in cs];conditions=[];trees={};controls=[]
    def tree(e,fs):
        nonlocal n
        if len(fs)==1:return ds[e,fs[0]]
        opts=set.union(*map(set,fs))-set.intersection(*map(set,fs));key=min(opts,key=lambda k:(abs(len(fs)-2*sum(k in f for f in fs)),len(k),k));a=tree(e,[f for f in fs if key in f]);b=tree(e,[f for f in fs if key not in f]);n+=1;g=n;controls.append(g);vs=[ds[e,f] for f in fs];conditions.extend([[-g,-vs[0],v] for v in vs[1:]]+[[-g,vs[0],-v] for v in vs[1:]]);return key,a,b
    for e in sorted(by):trees[e]=tree(e,sorted(by[e],key=lambda f:sorted(f)))
    with Solver(name='g4',bootstrap_with=clauses+conditions) as s:
        assert s.solve();fixed=[]
        for g in reversed(controls):
            if s.solve(assumptions=[*fixed,g]):fixed.append(g)
        assert s.solve(assumptions=fixed);m=set(s.get_model())
    def read(t):
        if isinstance(t,int):return 1 if t in m else 2
        k,a,b=t;a=read(a);b=read(b);return a if a==b else [k,a,b]
    from functools import lru_cache
    def compact(e,t):
        @lru_cache(None)
        def rec(fs):
            signs={choose(t,f) for f in fs}
            if len(signs)==1:return 0,signs.pop()
            keys=sorted(set.union(*map(set,fs))-set.intersection(*map(set,fs)))
            best=None
            for k in keys:
                na,a=rec(tuple(f for f in fs if k in f));nb,b=rec(tuple(f for f in fs if k not in f))
                if best is None or na+nb+1<best[0]:best=(na+nb+1,[k,a,b])
            return best
        return rec(tuple(sorted(by[e],key=lambda f:sorted(f))))[1]
    return {e:compact(e,read(t)) for e,t in trees.items()}


def choose(t,f):
    while isinstance(t,list):k,a,b=t;t=a if k in f else b
    return t

if __name__=='__main__':
    by,cs=contexts(prepare());
    if '--build' in sys.argv:FILE.write_text(json.dumps(fit(by,cs),indent=1)+'\n')
    rule=json.loads(FILE.read_text());assert all(any(choose(rule[e],f)==c for e,f in q) for c,q in cs)
    def tests(t):return {t[0]}|tests(t[1])|tests(t[2]) if isinstance(t,list) else set()
    assert {e for e,t in rule.items() if tests(t)&{'A','B'}}=={'N/gP'}
    assert rule['N/gP']==['A',1,['B',1,2]]
    assert rule['S/gP']==1
    print('Only N/gP uses preview: positive iff A or B. S/gP is positive.')
    print('Other observation-dependent rules:',sum(isinstance(t,list) for t in rule.values())-1)
