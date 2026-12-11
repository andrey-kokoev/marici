"""Back-propagate the revised-seed +4 condition through -4, without listing legal parents."""
from itertools import combinations
import z3 as z
from ramsey34_project_eighth_row import sat
from ramsey34_partial_pair_refinement import h,corners as key

H=h[:6];edges=list(combinations(H,2)); old=sorted({key(*e) for e in edges});spokes=[key(i,-4) for i in H];fresh=sorted(set(spokes)-set(old));v={k:z.Bool(str(k)) for k in old+fresh};a,b=key(1,-4),key(-3,-4);assert set(fresh)=={a,b}
clauses=[]
for n,bad in ((3,True),(4,False)):
    for q in combinations((*H,-4),n):
        s={key(*e) for e in combinations(q,2)};cl=z.Or(*[(z.Not(v[k]) if bad else v[k]) for k in sorted(s)]);clauses.append((q,cl))
P=z.And(*[cl for q,cl in clauses if -4 not in q]); N=z.And(*[cl for q,cl in clauses if -4 in q]); keep=v[key(1,-2)];branch=[z.simplify(z.substitute(N,(v[a],z.BoolVal(True)),(v[b],z.BoolVal(val)))) for val in (False,True)];F=z.And(keep,z.Or(*branch));m=sat(P,F);assert m is not None
lits={k:(v[k] if z.is_true(m.eval(v[k],model_completion=True)) else z.Not(v[k])) for k in old};assert all(sat(P,F,z.Not(l)) is None for l in lits.values());assert sat(P,keep,branch[0]) is None
assert sat(P,keep,z.Not(F)) is not None
for size in range(1,len(old)+1):
    seps=[ks for ks in combinations(old,size) if sat(P,*[lits[k] for k in ks],z.Not(F)) is None];
    if seps:break
print('minimal size',size,'separators',[[str(lits[k]) for k in ks] for ks in seps]);d={k:int(z.is_true(m.eval(v[k]))) for k in old}|{a:1,b:1};print('old ones',[k for k in old if d[k]],'row',[d[k] for k in spokes]);q=(-1,-2,-3,-4);print('named four:',[(e,key(*e),d[key(*e)]) for e in combinations(q,2)]);assert [d[key(*e)] for e in combinations(q,2)]==[0,0,0,0,0,1]
