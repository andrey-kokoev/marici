"""Keep the marked 16 and the verified six footprints except for selected
columns. Test what legality forces; separately rerun the unchanged batch writer
with those columns promoted to batch vertices (withhold even mutual old links)."""
from itertools import combinations
from collections import Counter
from pysat.solvers import Solver
from check_cross_route_return import initial_pair,two_arm_step,run
from ramsey_batch_links import wire_footprints
p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));base=[{j for j in range(16) if j!=i and m[tuple(sorted((i,j)))]} for i in range(16)];rr=(685,6930,7855,16717,44008,50707);target,_=wire_footprints(base,[{i for i in range(16) if r>>i&1} for r in rr],(4,5));V=range(22);ix={e:i+1 for i,e in enumerate(combinations(V,2))};cl=[]
for k,b in [(4,True),(5,False)]:
 for q in combinations(V,k):
    if any((j in target[i])!=b for i,j in combinations(q,2) if j<16):continue
    cl.append([ix[i,j]*(-1 if b else 1) for i,j in combinations(q,2) if j>=16])
with Solver(name='cadical195',bootstrap_with=cl) as sol:
 for group in ([(v,) for v in range(16)],[(14,15),(13,14,15),tuple(range(8,16))]):
    for hide in group:
        old=[i for i in range(16) if i not in hide];known=[ix[i,j]*(1 if j in target[i] else -1) for i in old for j in range(16,22)];assert sol.solve(assumptions=known)
        missing=[(i,j) for i in hide for j in range(16,22)];amb=[(i,j) for i,j in missing if sol.solve(assumptions=known+[ix[i,j]*(-1 if j in target[i] else 1)])];order=old+list(hide)+list(range(16,22));h=[{j for j,v in enumerate(order) if v in target[u]} for u in order];S=set(range(len(old)))
        try:
            out,tr=wire_footprints([s&S for s in h[:len(old)]],[s&S for s in h[len(old):]],(4,5));diff=[(order[i],order[j]) for i,j in combinations(range(len(h)),2) if (j in out[i])!=(j in h[i])];status='exact' if not diff else 'different '+str(diff)
        except ValueError as e:status='rejected '+str(e)
        print(hide,'undetermined',len(amb),'of',len(missing),'writer',status)
        if len(hide)>1 and len(amb)<=6:
            signs=[s for s in range(1<<len(amb)) if sol.solve(assumptions=known+[ix[e]*(1 if s>>j&1 else -1) for j,e in enumerate(amb)])];print('ambiguous links',amb,'joint patterns',signs,'target',sum(1<<k for k,(i,j) in enumerate(amb) if j in target[i]))
