"""Run the catalogue row enumerator specialized to a 17-vertex base (argv[1])."""
from check_mate_batch_symmetry import A as g
from check_pivot_preparation import pentagon_bags,blue_pair_templates
from itertools import combinations
from pathlib import Path
import subprocess,sys
V=set(range(17));p=13;N=g[p];H=V-N-{p};tw,=[s for s in pentagon_bags(g,H) if len(s)==2];W,double=blue_pair_templates(g)[tuple(sorted(tw))];a,b=W-double-N;blocked=g[a]&g[b];source=7;assert source in (a,b)
R={source}|(g[source]-blocked);B=tw|blocked|(W-R);assert not R&B
print('must meet',sorted(R),'must miss',sorted(B));mask=lambda S:sum(1<<i for i in S)
res=subprocess.run([sys.argv[1],str(Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6')],input=' '.join(str(mask(r)) for r in g),text=True,capture_output=True,check=True);print(res.stderr.strip());catalog=set(map(int,res.stdout.split()));cs=[(mask(q),b) for k,b in [(3,True),(4,False)] for q in combinations(sorted(V),k) if all((j in g[i])==b for i,j in combinations(q,2))];legal={r for r in catalog if all((r&t!=t if b else r&t!=0) for t,b in cs)};req=mask(R);miss=mask(B);ok=[r for r in legal if r&req==req and not r&miss];print('catalogue / legal / fixed',len(catalog),len(legal),len(ok));print('legal meeting R',sum(r&req==req for r in legal),'legal missing B',sum(not r&miss for r in legal));
for r in sorted(ok):print('row',[i for i in sorted(V) if r>>i&1])
if legal and not ok:
    marks=sorted(R|B);fits=lambda r,i:bool(r>>i&1)==(i in R)
    for k in range(1,len(marks)+1):
        bad=[q for q in combinations(marks,k) if not any(all(fits(r,i) for i in q) for r in legal)]
        if bad:print('smallest conflicting sets',bad);break
# Compare fixed marks only. Do not charge for a previously open contact.
templates=blue_pair_templates(g)
def preserves_pairs(r):
    return all(r&mask(anchors) or len({(r>>v)&1 for v in pair})==1 for anchors,(_,pair) in templates.items())
for label,pool in [('legal',legal),('also preserve anchored pairs',set(filter(preserves_pairs,legal)))]:
    delta=lambda r:(r&(req|miss))^req
    distance=min(delta(r).bit_count() for r in pool)
    print(label,'count',len(pool),'minimum',distance)
    for r in sorted(pool):
        if delta(r).bit_count()==distance:print('drop',sorted(i for i in R if not r>>i&1),'add',sorted(i for i in B if r>>i&1),'row',sorted(i for i in V if r>>i&1))
local={r for r in range(1<<len(V)) if preserves_pairs(r) and all((r&t!=t if b else r&t!=0) for t,b in cs)}
for label,pool in [('catalogue',set(filter(preserves_pairs,legal))),('local',local)]:
    print(label,'total',len(pool),'miss 11 / meet 2 / meet 9:',[sum(bool(r>>i&1)==b for r in pool) for i,b in [(11,False),(2,True),(9,True)]])
assert mask({0,1,3,6,7,11}) in local
