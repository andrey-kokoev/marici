"""Check a recognized rim on the catalogued 18. argv[1]: order-18 row enumerator."""
from check_mate_batch_symmetry import A
from check_pivot_preparation import marks
from itertools import combinations
from pathlib import Path
import sys,subprocess
mask=lambda s:sum(1<<v for v in s)
V=set(range(18));h=[s.copy() for s in A]+[{1,2,7,10,11,12}];
for v in h[-1]:h[v].add(17)
m,=marks(h);free=V-m.meet-m.miss;req={}
for k,b in [(3,True),(4,False)]:
    covered=m.miss if b else m.meet
    needs={frozenset(q)&free for q in combinations(sorted(V-covered),k) if all((j in h[i])==b for i,j in combinations(q,2))}
    req[not b]=[s for s in needs if not any(t<s for t in needs)]
print('meet/miss',[(c,sorted(map(sorted,S))) for c,S in req.items()],'source first on free',sorted(h[m.source]&free))
res=subprocess.run([sys.argv[1],str(Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6')],input=' '.join(str(mask(s)) for s in h),text=True,capture_output=True,check=True);catalog=set(map(int,res.stdout.split()));print(res.stderr.strip());
cs=[(mask(q),b) for k,b in [(3,True),(4,False)] for q in combinations(sorted(V),k) if all((j in h[i])==b for i,j in combinations(q,2))];ok=[r for r in catalog if all((r&t!=t if b else r&t!=0) for t,b in cs)];print('catalogue',len(catalog),'legal',len(ok));fixed=mask(m.meet|m.miss);R=mask(m.meet);print('fixed fit',[[i for i in sorted(free) if r>>i&1] for r in ok if r&fixed==R]);
if ok:
 d=min(((r&fixed)^R).bit_count() for r in ok);print('min fixed changes',d,[(sorted(i for i in V if ((r&fixed)^R)>>i&1),sorted(i for i in V if r>>i&1)) for r in ok if ((r&fixed)^R).bit_count()==d]);
