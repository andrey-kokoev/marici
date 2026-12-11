"""B1 vs B2 from predecessor masks only. One fixed maximal arm and conditional
five-set weights. In a tight three-unit case propagate all remaining miss tests.
Never list four-arm choices. --generate creates receipts; default uses integer checks.
"""
import sys,json
from pathlib import Path
from fractions import Fraction
from collections import Counter
from ramsey_b1_bridge_budget import inds,weights
base=Path(__file__).parent; src=json.loads((base/'ramsey_bound_six_four_arms.json').read_text())['cores'];path=base/'ramsey_intact_first_arm_receipts.json';generate='--generate' in sys.argv;receipts={} if generate else json.loads(path.read_text());labels=lambda s:tuple(i for i in range(17) if s>>i&1)

def propagate(H,T,anchor):
    G=[g[:] for g in H]
    while all(G):
        change=False
        for t in T:
            must=[j for j,g in enumerate(G) if all(not s&t for s in g)];budget=6-t.bit_count()-int(not anchor&t)
            if len(must)>budget:return None
            if len(must)==budget:
                for j,g in enumerate(G):
                    if j not in must:
                        keep=[s for s in g if s&t];change|=len(keep)!=len(g);G[j]=keep
        if not change:return G

for key in ('B1','B2'):
    N=src[key]['masks'];T=inds(N,(1<<17)-1);five=[t for t in T if t.bit_count()==5];F=[s for s in T if not any(s!=t and s&t==s for t in T)];hist=Counter();output=None
    for a in F:
        candidates=[s for s in F if all((s|a)&t for t in five)];demands=[t for t in five if t&a];tag=key+'-'+str(a)
        if generate:receipts[tag]=weights(candidates,demands)
        z={int(k):v for k,v in receipts[tag].items()};assert set(z)<=set(demands) and all(type(w)==int and w>0 for w in z.values());c=min(sum(w for t,w in z.items() if not s&t) for s in candidates);assert c>0
        bound=Fraction(sum(z.values()),c);hist[bound]+=1
        if output or bound!=3 or len(z)!=3 or c!=1:continue
        groups=[[s for s in candidates if [t for t in z if not s&t]==[u]] for u in z];g=propagate(groups,T,a)
        if not g:continue
        # Pick one least-mask value in a smallest remaining group. No backtracking.
        before=list(map(len,g));h=[r[:] for r in g];chosen=[]
        while h and any(len(r)>1 for r in h):
            j=min((i for i,r in enumerate(h) if len(r)>1),key=lambda i:len(h[i]));h[j]=[min(h[j])];chosen.append((j,labels(h[j][0])));h=propagate(h,T,a)
        if h:
            arms=[a]+[r[0] for r in h];assert all(t.bit_count()+sum(not s&t for s in arms)<=6 for t in T)
            output=dict(anchor=labels(a),demands=list(map(labels,z)),sizes=list(map(len,groups)),after=before,choices=chosen,arms=list(map(labels,arms)))
    print(key,'conditional bounds',dict(sorted(hist.items())),'witness',output);assert (output is None and max(hist)<3) if key=='B1' else output is not None
if generate:path.write_text(json.dumps(receipts,separators=(',',':'))+'\n')
