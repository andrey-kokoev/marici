"""Enumerate triangle covers independently of the parity proof. A,B,C form the
core; apex i sees A,B,C and X. X sees C but not A or B. No apex-apex edges."""
from itertools import combinations
from collections import Counter

def check(t):
    A,B,C,X=range(4);tips=range(4,4+t);E=set(combinations((A,B,C),2))|{(C,X)}|{(v,i) for i in tips for v in (A,B,C,X)};P=sorted(E);tri=[s for s in combinations(range(4+t),3) if E.issuperset(combinations(s,2))];masks=[sum(1<<P.index(e) for e in combinations(s,2)) for s in tri];full=(1<<len(P))-1;primary=[tri.index((A,B,i)) for i in tips];weights=Counter();counts=Counter()
    def visit(i,U,S):
        if i==len(tri):
            if U==full:
                a=sum((S>>j)&1 for j in primary);counts[S.bit_count()%2]+=1;weights[a]+=(-1)**S.bit_count()
            return
        visit(i+1,U,S);visit(i+1,U|masks[i],S|(1<<i))
    visit(0,0,0);assert weights[0]==(-1)**(t+1) and weights[t]==1 and all(weights[a]==0 for a in range(1,t));return counts[0],counts[1],sum(weights.values())
if __name__=='__main__':
 for t in range(1,5):print(t,check(t))
