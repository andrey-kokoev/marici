"""Eliminate x by substitution, then prove equivalences over old keys by UNSAT, not a parent census.
Run: uv run --no-project --with z3-solver python research/grothendieck/checkers/ramsey34_project_eighth_row.py
"""
from itertools import combinations
from collections import Counter
import z3 as z
from ramsey34_partial_pair_refinement import h,original,corners

def sat(*conditions):
    s=z.Solver();s.add(*conditions);v=s.check();assert v in (z.sat,z.unsat);return s.model() if v==z.sat else None

def run(key):
    oldedges=list(combinations(h[:-1],2));weights=Counter(key(*e) for e in oldedges);keys=sorted(weights);xkey,={key(v,4) for v in h[:-1]}-set(keys)
    var={k:z.Bool(str(k)) for k in keys+[xkey]};x=var[xkey];old=[];new=[]
    for size,bad in ((3,True),(4,False)):
        for q in combinations(h,size):
            vs={key(*e) for e in combinations(q,2)};cl=z.Or(*[(z.Not(var[k]) if bad else var[k]) for k in sorted(vs)]);(new if 4 in q else old).append((q,cl))
    P=z.And(*[c for q,c in old]);N=z.And(*[c for q,c in new]);branches=[z.simplify(z.substitute(N,(x,z.BoolVal(v)))) for v in (False,True)];F=z.Or(*branches);W=z.PbEq([(var[k],n) for k,n in weights.items()],9)
    assert sat(P,F,z.Not(W)) is None and sat(P,W,z.Not(F)) is None
    m=sat(P,F);assert m is not None and sat(P,branches[1]) is None
    lits={k:(var[k] if z.is_true(m.eval(var[k],model_completion=True)) else z.Not(var[k])) for k in keys}
    for n in range(1,len(keys)+1):
        seps=[ks for ks in combinations(keys,n) if sat(P,*[lits[k] for k in ks],z.Not(F)) is None]
        if seps:break
    print('minimal size',n,'separators',[[str(lits[k]) for k in ks] for ks in seps]);on=[(k,weights[k]) for k in keys if z.is_true(m.eval(var[k]))];print('unit keys and multiplicities:',on)
    assert all(sat(P,F,z.Not(l)) is None for l in lits.values())
    # Which small collection of new obligations already suffices to select an old parent?
    # Retain the same shared x, and drop redundant obligations relative to old legality.
    core=new[:]
    for item in new:
        t=[v for v in core if v is not item]
        if sat(P,z.And(*[c for q,c in t]),z.Not(F)) is None:core=t
    print('sufficient insertion obligations, deletion-minimal for this order:',[q for q,c in core]);print('nine iff finish; only x=0')
if __name__=='__main__':
    run(original);run(corners)
