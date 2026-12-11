"""Extract four-site certificates for Q/tR with the other top signs open."""
from random import Random
from check_no_left_top_metric_tests import setup,BASE,EXTRA,name,FILE,json,combinations,pivot,Solver

def run():
    rs,fs=setup();rule=json.loads(FILE.read_text());rng=Random(42);seen={};edges=list(combinations(range(18),2));target=edges.index((1,17))+1
    for i,((ns,t),f) in enumerate(zip(rs,fs,strict=True)):
        v=t.copy();tag=''.join(str(int(e in f)) for e in BASE+(EXTRA,));pattern=''.join('+' if t[1,j]==1 else '-' for j in (10,11,14));goal=-target if pattern=='+++' else target
        for (x,j),b in t.items():
            if j==16 and not b:v[x,j]=1 if name((x,j)) in rule[tag] else 2
        db={}
        for q in combinations(ns,4):
            es=[e for e in combinations(q,2) if e!=pivot]
            for b in (1,2):
                if not any(v[e]==b for e in es):
                    c=tuple((3-2*b)*(edges.index(e)+1) for e in es if not v[e]);db.setdefault(c,q)
        with Solver(name='g4',bootstrap_with=list(db)) as sat:assert sat.solve() and not sat.solve(assumptions=[-goal])
        # Short positive-side proof. In four classes the negative star spoke
        # selects the same three quartets. At -++ use dP instead of the absent tQ.
        if goal>0:
            h=11 if pattern[1]=='-' else 14
            qs=[(1,4,9,17),(1,4,h,17),(9,h,16,17)] if pattern!='-++' else [(1,4,9,17),(9,10,11,17),(9,10,14,17),(0,11,14,17)]
            cs=[]
            for q in qs:
                assert set(q)<=set(ns);es=[e for e in combinations(q,2) if e!=pivot]
                for b in (1,2):
                    if not any(v[e]==b for e in es):cs.append([(3-2*b)*(edges.index(e)+1) for e in es if not v[e]])
            with Solver(name='g4',bootstrap_with=cs) as sat:assert sat.solve() and not sat.solve(assumptions=[-goal])
        best=None
        for js in seen.get(goal,[]):
            if set(js)<=db.keys() and (best is None or len(js)<len(best)):best=js
        if best is None:
            clauses=list(db);acts=list(range(200,200+len(clauses)));idx=dict(zip(acts,clauses))
            with Solver(name='g4',bootstrap_with=[[-goal]]+[[-a,*idx[a]] for a in acts]) as sat:
                for _ in range(150):
                    rng.shuffle(acts);assert not sat.solve(assumptions=acts);core=sat.get_core();rng.shuffle(core)
                    for a in core[:]:
                        if a in core and not sat.solve(assumptions=[b for b in core if b!=a]):core=sat.get_core()
                    if best is None or len(core)<len(best):best=[idx[a] for a in core]
            seen.setdefault(goal,[]).append(best)
        with Solver(name='g4',bootstrap_with=best) as sat:assert not sat.solve(assumptions=[-goal])
        print(i,pattern,len(best),[(db[c],[(('+' if x>0 else '-')+name(edges[abs(x)-1])) for x in c]) for c in best]);
if __name__=='__main__':run()
