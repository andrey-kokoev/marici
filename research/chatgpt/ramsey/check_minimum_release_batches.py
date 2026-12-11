"""Which minimum releases coexist? Grow sorted multisets; do not discard a
branch by choosing a single completed row. All contacts not specified by a
release are free, as are all internal links. Directly verify SAT witnesses."""
from itertools import combinations as K,combinations_with_replacement as KR
from pysat.solvers import Solver
from check_55_recursive_common_misses import run

def problem(g,k):
    n=len(g);new=range(n,n+k);V=range(n+k);var={e:i for i,e in enumerate((e for e in K(V,2) if e[1]>=n),1)};cs=[]
    for m in range(1,min(5,k)+1):
        for old in K(range(n),5-m):
            colors={j in g[i] for i,j in K(old,2)}
            for b in (False,True):
                if colors-{b}:continue
                for q in K(new,m):cs.append([var[e]*(-1 if b else 1) for e in K(old+q,2) if e[1]>=n])
    return Solver(name='cadical195',bootstrap_with=cs),var

def audit(via):
    g=run(via,False);n=len(g);F=sorted(set.intersection(*g[24:]));s,v=problem(g,1)
    def pins(v,i,D):return [v[u,i]*(-1 if u in D else 1) for u in F]
    with s:
        for d in range(len(F)+1):
            masks=[q for q in K(F,d) if s.solve(assumptions=pins(v,n,q))]
            if masks:break
    print(via,'masks',masks,flush=True);last={(i,) for i in range(len(masks))};depth=[1]*len(masks)
    for k in range(2,8):
        ok=set();s,v=problem(g,k);one=None
        with s:
            for pat in KR(range(len(masks)),k):
                if not all(pat[:i]+pat[i+1:] in last for i in range(k)):continue
                if s.solve(assumptions=[l for i,j in enumerate(pat,n) for l in pins(v,i,masks[j])]):
                    ok.add(pat)
                    for j in pat:depth[j]=k
                    if one is None:
                        z=set(s.get_model());one=pat;N=range(n+k);assert all(len({(j in g[i]) if j<n else v[i,j] in z for i,j in K(q,2)})==2 for q in K(N,5))
        print('new',k,'possible multisets',len(ok),'witness pattern',one,'depth per mask',depth,flush=True)
        if k==2:print('legal pairs',sorted(ok),flush=True)
        if len(ok)<=12:print('survivors',sorted(ok),flush=True)
        if not ok:break
        last=ok
if __name__=='__main__':
    for via in ((3,5),(4,4)):audit(via)
