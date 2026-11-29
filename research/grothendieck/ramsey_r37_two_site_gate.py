"""Same two-site necessary test on all 33-edge cores. Retain just the chosen
rows touching either marked site. They must meet both degree deficits exactly
within six slots and no independent five may be missed twice."""
from itertools import combinations
from collections import Counter
from ramsey_r37_regular_gate import graph,panel,data,gate

def audit(line):
 g=graph(line);I,_=data(line);F=[s for s in I if s.bit_count()==5];bad={r:sum(1<<i for i,s in enumerate(F) if r&s==0) for r in F};ds=[6-x.bit_count() for x in g];fail=[]
 for i,j in combinations(range(16),2):
    rows=[(r>>i&1,r>>j&1,bad[r]) for r in F if r&((1<<i)|(1<<j))]
    def fits(q,p,slots,start,used):
        if q==p==0:return True
        if max(q,p)>slots:return False
        for h in range(start,len(rows)):
            a,b,m=rows[h]
            if a<=q and b<=p and not m&used and fits(q-a,p-b,slots-1,h,used|m):return True
        return False
    if not fits(ds[i],ds[j],6,0,0):fail.append((i,j))
 return fail
if __name__=='__main__':
 P=panel(16);ids=[i for i,s in enumerate(P) if sum(x.bit_count() for x in graph(s))==66 and not gate(s)];hist=Counter();ex=None
 for i in ids:
    f=audit(P[i]);hist[len(f)]+=1
    if f and ex is None:ex=(i,f[0]);
 print('input',len(ids),'failed-pair histogram',hist,'first',ex,'surviving ids',[i for i in ids if not audit(P[i])])
