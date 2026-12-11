"""Check top-image rules that read signs, not distances."""
from itertools import combinations
from pathlib import Path
import json,sys
from check_no_left_cross_fan import cross_rows,FILE as PREVIOUS
from check_no_left_length_toggle import pivot,first,name

FILE=Path(__file__).with_name('no_left_top_signs.json')

def data():
    rule=json.loads(PREVIOUS.read_text());rows=[]
    for bit,ns,t,_ in cross_rows():
        for e in t:
            if e[1]>=15 or e==pivot or t[e]:continue
            assert name(e) not in rule['toggles'];t[e]=1 if (bit if e==first else name(e) in rule['positive']) else 2
        rows.append((ns,t))
    return rows

def build(rows,budget):
    from pysat.solvers import Solver
    from pysat.card import CardEnc
    ids={};clauses=[]
    def var(k):return ids.setdefault(k,len(ids)+1)
    features={};gates={};targets=sorted({e for _,t in rows for e,z in t.items() if not z and e!=pivot})
    for e in targets:
        ri=[i for i,(_,t) in enumerate(rows) if t.get(e)==0];seen=set()
        features[e]=[]
        for f in sorted(set.intersection(*(set(rows[i][1]) for i in ri)),key=lambda f:(f[1]>=15,not bool(set(e)&set(f)),f)):
            if f==pivot or f[1]>=15:continue
            vec=tuple(rows[i][1][f]==1 for i in ri)
            if len(set(vec))<2:continue
            seen.add(vec);features[e].append(f);gates[e,f]=var(('gate',e,f))
    for i,(ns,t) in enumerate(rows):
        for e,z in t.items():
            y=var((i,e))
            if z:clauses.append([y if z==1 else -y]);continue
            if e==pivot:continue
            prev=var(('base',e))
            for f in features[e]:
                if t[f]!=1:continue
                x=gates[e,f];w=var((i,e,f));clauses.extend(([prev,x,-w],[-prev,-x,-w],[prev,-x,w],[-prev,x,w]));prev=w
            clauses.extend(([prev,-y],[-prev,y]))
        for q in combinations(ns,4):
            v=[var((i,e)) for e in combinations(q,2) if e!=pivot];clauses.extend([v,[-x for x in v]])
    switches={f:var(('use',f)) for _,f in gates}
    clauses.extend([-x,switches[f]] for (_,f),x in gates.items())
    clauses+=CardEnc.atmost(list(switches.values()),bound=budget,top_id=len(ids)).clauses
    with Solver(name='g4',bootstrap_with=clauses) as s:
        if not s.solve():return None
        off=[]
        for x in reversed(list(gates.values())):
            if s.solve(assumptions=off+[-x]):off.append(-x)
        assert s.solve(assumptions=off);m=set(s.get_model())
    return {name(e):[var(('base',e)) in m,[name(f) for f in features[e] if gates[e,f] in m]] for e in targets}

def check(rows,rule):
    for ns,t in rows:
        env={name(e):z for e,z in t.items()};out=t.copy()
        for e,z in t.items():
            if z or e==pivot:continue
            earlier={name(f) for f,v in t.items() if f[1]<15 and v};base,fs=rule[name(e)];assert set(fs)<=earlier
            out[e]=1 if base^(sum(env[f]==1 for f in fs)%2) else 2
        assert not out[pivot]
        for q in combinations(ns,4):assert {out[e] for e in combinations(q,2) if e!=pivot}=={1,2}

if __name__=='__main__':
    rows=data()
    if '--build' in sys.argv:
        for budget in range(1,10):
            r=build(rows,budget);print('sign budget',budget,'feasible:',r is not None,flush=True)
            if r:break
        assert r;FILE.write_text(json.dumps(r,indent=1)+'\n')
    r=json.loads(FILE.read_text());check(rows,r);print('Checked',len(rows),'classes;',len(r),'top pair rules;',sum(bool(fs) for _,fs in r.values()),'variable rules.')
