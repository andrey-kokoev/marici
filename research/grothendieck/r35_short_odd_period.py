"""Find shortest odd periods using only the two red directions, not the target alpha."""
for n,k,witness in [(13,5,[0,2,4,6]),(19,4,[0,2,5,7,10,13,16]),(29,7,list(range(0,21,2)))]:
 for L in range(1,n+1,2):
    periods=[(a,b) for a in range(-L,L+1) for b in range(-L,L+1) if abs(a)+abs(b)==L and (a+k*b)%n==0];
    if periods:break
 a,b=periods[0];step=lambda t:1 if t>0 else -1;pos=0;P=[]
 for h in [step(a)]*abs(a)+[step(b)*k]*abs(b):P.append(pos);pos=(pos+h)%n
 assert pos==0 and len(set(P))==L;assert all((x-y)%n not in {1,n-1,k,n-k} for i,x in enumerate(witness) for y in witness[i+1:]);print(n,k,'length',L,'periods',periods,'bound',n*(L//2)//L,'attained lower bound',len(witness))
