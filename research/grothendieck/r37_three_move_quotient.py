"""K4-free compatibility graph => horizon <=3. Check that the triple verdict descends to pair classes rather than assuming it. Panel: earlier 19-site control and first 32 three-deletions of record 7."""
from itertools import product,islice
from r37_small_growth_quotient import *

def audit(a):
 L,T,Q,_=compress(a);classes=range(len(Q));n=len(a);R=[s for s in independent_sets(a) if s.bit_count()==4];
 if any(Q[i][i] for i in classes):return 'loop',None
 tri=[(i,j,k) for i,j,k in combinations(classes,3) if Q[i][j] and Q[i][k] and Q[j][k]]
 if any(all(Q[i][v] for i in t) for t in tri for v in classes if v>t[-1]):return 'K4',None
 groups=[[s for s,t in zip(L,T) if t==i] for i in classes];profiles={};labelled=0
 for i,j,k in tri:
    for u,v,w in product(range(2),repeat=3):
        if not(Q[i][j]&(1<<u) and Q[i][k]&(1<<v) and Q[j][k]&(1<<w)):continue
        outcomes=set()
        for s,t,h in product(groups[i],groups[j],groups[k]):
            ok=not (u and v and w) and (bool(u or v or w) or all(q&(s|t|h) for q in R));outcomes.add(ok);labelled+=1
            # Independent oracle: directly check completed graph triangles and alpha.
            from r37_future_equivalence import attach
            from r37_chart_reach import independent
            b=attach(attach(attach(a,s),t|u<<n),h|v<<n|w<<(n+1));direct=not independent(b,(1<<len(b))-1,7) and not any(b[x]&b[y] for x,y in combinations(range(len(b)),2) if b[x]>>y&1);assert bool(ok)==direct
        profiles[i,j,k,u,v,w]=sorted(outcomes)
 return ('splits' if any(len(a)>1 for a in profiles.values()) else 'exact'),(len(L),len(Q),profiles,labelled)
if __name__=='__main__':
 lines=SRC.read_text().splitlines();print('control',audit(induce(decode(lines[6]),range(3,22))))
 g=decode(lines[7]);C=Counter();num=0
 for d in islice(combinations(range(22),3),32):
    kind,data=audit(induce(g,[i for i in range(22) if i not in d]));C[kind]+=1
    if data:num+=data[-1]
    if kind=='splits':print('split witness deletion',d,'same class and link pattern',[(k,v) for k,v in data[2].items() if len(v)>1])
 print('panel',C,'direct triple checks',num)
