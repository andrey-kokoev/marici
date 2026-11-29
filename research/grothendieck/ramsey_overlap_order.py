"""Check low-order free intersections against every future term at the octagon cut;
parity trades illustrate sharpness in unrestricted bounded-size incidence systems."""
from itertools import combinations
from functools import reduce
from operator import and_
from ramsey_overlap_suffix import extend,terms

def profile(u,v,S,n,order):
 f=((1<<n)-1)^(u|v);blocked=tuple(j for j,d in enumerate(S) if extend(u,v,d) is None);counts=[]
 for c in (False,True):
    masks=[s for j,(s,t) in enumerate(S) if j not in blocked and t==c]
    for h in range(1,order+1):counts.extend((reduce(and_,t,f)).bit_count() for t in combinations(masks,h))
 return f.bit_count(),blocked,tuple(counts)

if __name__=='__main__':
 n=8;E={(i,j) for i,j in combinations(range(n),2) if j-i in (1,4,7)}
 D=sorted([(sum(1<<i for i in t),True) for t in E]+[(sum(1<<i for i in t),False) for t in combinations(range(n),3) if not E.intersection(combinations(t,2))]);S=D[-6:];states={(0,0)}
 for d in D[:-6]:states|={r for s in states if (r:=extend(*s,d)) is not None}
 for h in range(3):
    seen={};split=False
    for u,v in states:
        p=profile(u,v,S,n,h);out=terms(u,v,S,n);split|=p in seen and seen[p]!=out;seen[p]=out
    print(h,len(seen),'splits',split);assert h!=2 or not split
 for h in range(2,6):
    n=1<<h;S=[(sum(1<<x for x in range(n) if x>>j&1),True) for j in range(h)];even=sum(1<<x for x in range(n) if x.bit_count()%2==0);odd=((1<<n)-1)^even
    assert profile(even,0,S,n,h-1)==profile(odd,0,S,n,h-1) and profile(even,0,S,n,h)!=profile(odd,0,S,n,h)
