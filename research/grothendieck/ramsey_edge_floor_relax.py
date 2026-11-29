"""Can a sum of miss and edge-budget inequalities replace the integer search
for a 17-site minimum-degree-four root with <=39 edges? Rationally verify both
primal and dual bounds. A cost budget is an additional positive constraint."""
from ramsey_uniform_miss_rule import levels,parents
from ramsey_r36_root_fractional import simplex
from fractions import Fraction as Q
from collections import Counter

def problem(g):
 I=[s for s in range(1,1<<12) if all(not s&g[i] for i in range(12) if s>>i&1)];R=[s for s in I if s.bit_count()>=3];A=[[int(not r&s) for r in R] for s in I];b=[min(5-s.bit_count(),g[s.bit_length()-1].bit_count()) if s.bit_count()==1 else 5-s.bit_count() for s in I];A.append([r.bit_count() for r in R]);e=sum(v.bit_count() for v in g)//2;b.append(35-e);return I,R,A,b

def test(g,edge_cap=39):
 I,R,A,b=problem(g);b[-1]+=edge_cap-39;xf,yf=simplex(A,b);x=[Q(v).limit_denominator(1000000) for v in xf];y=[Q(v).limit_denominator(1000000) for v in yf];assert min(x+y)>=0 and all(sum(v*z for v,z in zip(row,x))<=h for row,h in zip(A,b)) and all(sum(z*v for z,v in zip(y,col))>=1 for col in zip(*A));val=sum(x);assert val==sum(v*h for v,h in zip(y,b));return val,x,y
if __name__=='__main__':
 survivors=[]
 for i,g in enumerate(parents(12,levels())):
    val,x,y=test(g);e=sum(v.bit_count() for v in g)//2;print(i,e,val,sum(v!=0 for v in y),flush=True)
    if val>=4:survivors.append((g,e,val))
 assert len(survivors)==1
 g,e,val=survivors[0];tighter=test(g,38)[0];assert (e,val,tighter)==(20,Q(209,52),Q(31,8));print('38-edge bound on survivor',tighter)
 # With 39 edges, every degree-four root must have the 20-edge core.
 h=2*39-4*17;low=17-h;high_neighbors=39-4*4-e;assert low==7 and 4-high_neighbors==1
 print('degree-four induced subgraph',low,'vertices, degree',4-high_neighbors)
