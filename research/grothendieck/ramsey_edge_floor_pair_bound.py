"""Look only at the two shortest contact rows. For each possible size of the
other two, test their separate minimum charges, not the joint assignments.
Features are the same on every core; no simplex or fitted weights."""
from itertools import combinations_with_replacement as cr
from ramsey_edge_floor_relax import problem,levels,parents

def probe(g,summed=True):
 I,R,A,b=problem(g);B=b[:-1];cost=b[-1];R.sort(key=int.bit_count);groups={}
 for j,s in enumerate(I):groups.setdefault(s.bit_count(),[]).append(j)
 U=[sum(1<<j for j,s in enumerate(I) if not s&r) for r in R];mask=lambda it:sum(1<<j for j in it)
 BM=[mask(j for j,v in enumerate(B) if v==i) for i in range(6)];surv=[]
 for i,j in cr(range(len(R)),2):
    s,t=R[i],R[j];d=t.bit_count();rem=cost-s.bit_count()-d
    if rem<2*d:continue
    both=U[i]&U[j];once=U[i]^U[j]
    if both&BM[1]:continue
    spent=BM[1]&(once|both)|BM[2]&both
    allowed={k:[u for r,u in zip(R,U) if r.bit_count()==k and not u&spent] for k in range(d,5)}
    for a,b2 in cr(range(d,5),2):
        if a+b2>rem or not allowed[a] or not allowed[b2]:continue
        # Obligations with one remaining miss unit must not be missed twice.
        # If each candidate in each pool must miss at least m of them, their
        # two lower bounds must fit in that pool of obligations.
        one=(BM[1]&~(once|both))|(BM[2]&once)|(BM[3]&both)
        tests=[one] if summed else []
        if summed:
            tests += [one&mask(js) for js in groups.values()]
            # Conditional on the obligations actually missed by a candidate,
            # but independently minimized over the two size classes.
        if any(min((u&z).bit_count() for u in allowed[a])+min((u&z).bit_count() for u in allowed[b2])>z.bit_count() for z in tests):continue
        surv.append((s,t,a,b2));break
 return surv
if __name__=='__main__':
 for idx,g in enumerate(parents(12,levels())):
    print(idx,sum(v.bit_count() for v in g)//2,len(probe(g,False)),len(probe(g)),flush=True)
