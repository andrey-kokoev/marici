"""Test a common four-site proof on the intersection of the +++ class facts."""
from check_no_left_top_metric_tests import setup,BASE,EXTRA,name,FILE,json,combinations,pivot,Solver
from random import Random
import sys

def run():
    rows,fs=setup();rule=json.loads(FILE.read_text());cuts=[]
    for i,((ns,t),f) in enumerate(zip(rows,fs,strict=True)):
        if not all(t[1,h]==1 for h in (10,11,14)):continue
        v=t.copy();tag=''.join(str(int(e in f)) for e in BASE+(EXTRA,));
        for (x,j),b in t.items():
            if j==16 and not b:v[x,j]=1 if name((x,j)) in rule[tag] else 2
        cuts.append((i,ns,v))
    ns=sorted(set.intersection(*(set(n) for _,n,t in cuts)));es=list(combinations(ns,2));common={e:next(iter(z)) if len(z:=set(t[e] for _,_,t in cuts))==1 else 0 for e in es};goal=es.index((1,17))+1;print('Common sites',ns);db={};qs=list(combinations(ns,4))
    for q in qs:
        pairs=[e for e in combinations(q,2) if e!=pivot]
        for b in (1,2):
            if not any(common[e]==b for e in pairs):db.setdefault(tuple((3-2*b)*(es.index(e)+1) for e in pairs if not common[e]),q)
    with Solver(name='g4',bootstrap_with=db.keys()) as s:
        assert s.solve();print('Positive feasible with common facts?',s.solve(assumptions=[goal]));
        if s.solve(assumptions=[goal]):return
    # Each signed list states: at least one listed spoke to tR has that sign.
    proof=[((0,2,14,17),1,(2,14)),((0,11,14,17),1,(11,14)),((1,2,11,17),2,(1,2,11)),((3,8,14,17),2,(8,14)),((1,10,14,17),2,(1,10,14)),((1,5,14,17),2,(1,5,14)),((5,8,10,17),1,(5,8,10))];clauses=[]
    for q,b,sites in proof:
        pairs=list(combinations(q,2));spokes={(x,17) for x in sites};assert all(common[e]==3-b for e in pairs if e not in spokes);clauses.append([(3-2*b)*(es.index(e)+1) for e in sorted(spokes)])
    with Solver(name='g4',bootstrap_with=clauses) as s:assert s.solve() and not s.solve(assumptions=[goal])
    print('Same seven quartets verified for',len(cuts),'classes.');
    if '--search' not in sys.argv:return
    acts=list(range(200,len(db)+200));cl=dict(zip(acts,db));rng=Random(9);best=None
    with Solver(name='g4',bootstrap_with=[[goal]]+[[-a,*cl[a]] for a in acts]) as s:
        for _ in range(300):
            rng.shuffle(acts);assert not s.solve(assumptions=acts);core=s.get_core();rng.shuffle(core)
            for a in core[:]:
                if a in core and not s.solve(assumptions=[b for b in core if b!=a]):core=s.get_core()
            if best is None or len(best)>len(core):best=core
    for a in best:print(db[cl[a]],[(('+' if x>0 else '-')+name(es[abs(x)-1])) for x in cl[a]])

if __name__=='__main__':run()
