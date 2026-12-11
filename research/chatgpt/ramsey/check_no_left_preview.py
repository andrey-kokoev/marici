"""Synthesize and verify an irrevocable fan policy with a length preview.
Decisions can depend on observations up to and including the current fan.
"""
from itertools import combinations
import json,sys
from pathlib import Path
from check_free_cut_extensions import refute

CERT=Path(__file__).with_name('no_left_preview_certificate.json')
from check_hinge_pivots import family


def tag(p,g):
    P,Q,R,S,N=p;sq=lambda a,b:sum((x[0]-y[0])**2 for x,y in zip(a,b));u=sq(P,Q)
    sites=list(p)+[g(h,x) for h in range(3) for x in p]
    return tuple(sq(sites[i],sites[j])==u for i,j in combinations(range(len(sites)),2))


def prepare():
    rows=[]
    for bits,(r,n,idx) in family((0,1,2),tag=tag):
        es=list(combinations(range(n),2));names=list(range(5))+[None]*(n-5)
        for h in range(3):
            for j in range(5):
                e=idx[0,j,h]
                if e is not None:
                    v=es[e][1];names[v]=names[v] if names[v] is not None else 5+5*h+j
        # Share variables only when the named sites and their observation
        # history through the current step agree. No future site count used.
        pref={v:(tuple(names[:v+1]),tuple(r[i] for i,e in enumerate(es) if e[1]<=v)) for v in range(5,n)}
        p=idx[4,4,0];keys=[(pref[b],a) if not r[i] and i!=p else None for i,(a,b) in enumerate(es)]
        clauses=[];ids={e:i for i,e in enumerate(es)}
        for q in combinations(range(n),4):
            ix=[ids[e] for e in combinations(q,2) if ids[e]!=p]
            for c in (1,2):
                if not any(r[i]==c for i in ix):clauses.append((c,[keys[i] for i in ix if not r[i]]))
        rows.append((bits,clauses))
    return rows


def program(rows,tests):
    table={};cs=[]
    for bits,obs in rows:
        label=tuple(bits[i] for i in tests)
        for c,keys in obs:
            cs.append(tuple((1 if c==1 else -1)*table.setdefault((label,key),len(table)+1) for key in keys))
    return table,cs


def search(rows):
    from pysat.solvers import Solver
    patterns={};
    for j in range(len(rows[0][0])):
        pattern=tuple(bits[j] for bits,_ in rows)
        if len(set(pattern))==2:patterns.setdefault(pattern,j)
    for k in range(4):
        for tests in combinations(patterns.values(),k):
            table,cs=program(rows,tests)
            with Solver(name='g4',bootstrap_with=cs) as s:
                if s.solve():return tests,{i for i in s.get_model() if i>0}
    raise AssertionError('no policy found')

def check(building):
    rows=prepare();pairs=list(combinations(range(20),2));patterns={}
    for i in range(len(pairs)):
        mask=tuple(bits[i] for bits,_ in rows)
        # Complementary answers induce the same partition.
        part=tuple(b!=mask[0] for b in mask);patterns.setdefault(part,i)
    if building:
        from pysat.solvers import Solver
        tests,pos=search(rows);cores={}
        for i in patterns.values():
            table,cs=program(rows,[i]);n=len(table)
            with Solver(name='g4',bootstrap_with=[[-(n+j+1),*cl] for j,cl in enumerate(cs)]) as sol:
                assert not sol.solve(assumptions=list(range(n+1,n+len(cs)+1)));core=sol.get_core()
                for a in core[:]:
                    if not sol.solve(assumptions=[b for b in core if b!=a]):core.remove(a)
                cores[str(i)]=sorted(a-n-1 for a in core)
        CERT.write_text(json.dumps(dict(tests=tests,positive=sorted(pos),cores=cores))+'\n')
    data=json.loads(CERT.read_text());tests=data['tests'];pos=set(data['positive']);table,cs=program(rows,tests)
    assert [pairs[i] for i in tests]==[(8,10),(10,15)]
    assert all(any((abs(x) in pos)==(x>0) for x in c) for c in cs)
    for i in patterns.values():
        _,cs=program(rows,[i]);assert refute([cs[j] for j in data['cores'][str(i)]])
    print(len(rows),'classes;',len(patterns),'single-test partitions refuted; two-test policy verified.')

if __name__=='__main__':check('--build' in sys.argv)
