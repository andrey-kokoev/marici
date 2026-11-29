"""Natural literal-occurrence action on a single k-host with all true-triangle clauses."""
from itertools import combinations

def fixed(k,cyc):
 a=k//2
 def p(i):return cyc[(cyc.index(i)+1)%len(cyc)] if i in cyc else i
 f=0
 for i,j in combinations(range(k),2):
    if {p(i),p(j)}!={i,j}:continue
    if (i<a)==(j<a):f+=1
    else:f+=sum(p(t)==t for t in range(k) if t not in (i,j))
 return f
for k in range(7,32,2):
 a=k//2;b=k-a;D=k*(k-1)//2+(k-3)*a*b
 x,y=(fixed(k,c) for c in ((0,1),(a,a+1)));assert fixed(k,())==D and y-x==2*(k-5)
 if k==7:
    # S3 multiplicities, in the order trivial, sign, standard.
    def mult(t,c):return ((D+3*t+2*c)//6,(D-3*t+2*c)//6,(D-c)//3)
    A=mult(x,fixed(k,(0,1,2)));B=mult(y,fixed(k,(a,a+1,a+2)));assert A==(23,4,21) and B==(26,3,20);print('S3 copies',A,B,'dimension floor',sum(max(i,j)*d for i,j,d in zip(A,B,(1,1,2))))
print('odd k=7..31: transposition gap confirmed')
