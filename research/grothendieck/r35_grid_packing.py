"""Audit the two-pentagon packing proof on the intrinsic grid coordinates."""
from itertools import combinations
V=set(range(13));P={0,1,2,3,8};Q={0,1,2,7,8};red=lambda i,j:(i-j)%13 in {1,5,8,12};shift=lambda s,t:{(i+t)%13 for i in s};ind=lambda s:not any(red(i,j) for i,j in combinations(s,2))
for H in (P,Q):assert [sum(red(i,j) for j in H) for i in H]==[2]*5
single=both=0
for t in combinations(V,5):
 S=set(t);f=lambda H:[len(S&shift(H,i)) for i in range(13)];x,y=f(P),f(Q)
 assert sum(x)==sum(y)==25 and all(x[i]-y[i]==int((3+i)%13 in S)-int((7+i)%13 in S) for i in range(13))
 if max(x)<=2:single+=1
 if max(x+y)<=2:
    both+=1;assert len(S^shift(S,4))==2 and any(S=={(a+4*j)%13 for j in range(5)} for a in V) and not ind(S)
print('five-site sets surviving all P windows / both:',single,both);W=next(t for t in combinations(sorted(V),4) if ind(t));print('independent four:',W)
