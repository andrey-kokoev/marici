"""Class-local four-site proofs for the head of the second frame join."""
from random import Random
from check_no_left_top_metric_tests import setup,BASE,EXTRA,name,FILE,json,combinations,pivot,Solver

def run():
    rs,fs=setup();rule=json.loads(FILE.read_text());rng=Random(7);edges=list(combinations(range(18),2));ids={e:i for i,e in enumerate(edges,1)};target=(9,17)
    for i,((ns,t),f) in enumerate(zip(rs,fs,strict=True)):
        tag=''.join(str(int(e in f)) for e in BASE+(EXTRA,));pat=''.join('+' if t[1,j]==1 else '-' for j in (10,11,14));v=t.copy()
        for e,b in t.items():
            if e[1]==16 and not b:v[e]=1 if name(e) in rule[tag] else 2
        if v[target]:print(i,pat,'already fixed:',v[target]);continue
        # Use the established Q/T result as a lemma.
        v[1,17]=2 if pat=='+++' else 1;db={}
        for q in combinations(ns,4):
            es=[e for e in combinations(q,2) if e!=pivot]
            for b in (1,2):
                if not any(v[e]==b for e in es):db.setdefault(tuple((3-2*b)*ids[e] for e in es if not v[e]),q)
        acts=list(range(200,200+len(db)));idx=dict(zip(acts,db));z=ids[target]
        with Solver(name='g4',bootstrap_with=db.keys()) as s:
            assert s.solve();options=[h for h in (z,-z) if s.solve(assumptions=[h])]
            if len(options)==2:
                assert s.solve(assumptions=[z]);m=set(s.get_model());m.remove(z);m.add(-z);assert all(any(h in m for h in c) for c in db);print(i,pat,'single-edge flip')
                for b in (1,2):
                    def allows(a,c):
                        e=tuple(sorted((a,c)));return e==pivot or (v[e] or (1 if ids[e] in m else 2))==b
                    neighbors=[a for a in ns if a not in target and all(allows(a,c) for c in target)];assert not any(allows(a,c) for a,c in combinations(neighbors,2));print('compatible neighbors',b,neighbors)
                continue
        with Solver(name='g4',bootstrap_with=[[-options[0]]]+[[-a,*idx[a]] for a in acts]) as s:
            best=None
            for _ in range(120):
                rng.shuffle(acts);assert not s.solve(assumptions=acts);core=s.get_core();rng.shuffle(core)
                for a in core[:]:
                    if a in core and not s.solve(assumptions=[b for b in core if b!=a]):core=s.get_core()
                if best is None or len(core)<len(best):best=core
            print(i,pat,options[0]>0,[(db[idx[a]],[(('+' if h>0 else '-')+name(edges[abs(h)-1])) for h in idx[a]]) for a in best])

if __name__=='__main__':run()
