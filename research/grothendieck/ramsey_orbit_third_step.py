"""Lift two-slot Mobius packets to reusable, role-indexed predicates on a path.
Prediction iterates third supports, not named pairs of first and second supports.
"""
from functools import lru_cache,reduce
from itertools import product
from ramsey_orbit_union_mobius import kernel
from ramsey_symbolic_orbit_weights import Algebra


def transfer(n=8):
    g=tuple(sum(1<<j for j in range(n) if abs(i-j)==1) for i in range(n));P=[tuple(range(n)),tuple(reversed(range(n)))];B=Algebra(2*n);AND=B.conj;NOT=B.neg
    I=[x for x in range(1<<n) if not x&(x<<1)];a=max(map(int.bit_count,I));L={k:[x for x in I if x.bit_count()==k] for k in range(a+1)}
    @lru_cache(None)
    def xor(x,y):
        if x==y:return 0
        if not x:return y
        if not y:return x
        if x==1:return NOT(y)
        if y==1:return NOT(x)
        i,l,h=B.nodes[x];j,b,c=B.nodes[y];z=min(i,j)
        return B.node(z,xor(l if i==z else x,b if j==z else y),xor(h if i==z else x,c if j==z else y))
    @lru_cache(None)
    def miss(u,v):return reduce(AND,(B.node(2*i+j,1,0) for j,m in enumerate((u,v)) for i in range(n) if m>>i&1),1)
    valid=reduce(AND,(NOT(AND(B.node(2*i+j,0,1),B.node(2*(i+1)+j,0,1))) for j in (0,1) for i in range(n-1)),1)
    disj=reduce(AND,(NOT(AND(B.node(2*i,0,1),B.node(2*i+1,0,1))) for i in range(n)),1)
    @lru_cache(None)
    def lift(packet):
        sw,terms=packet;pred=0
        for (u,v),mu in terms:
            if mu%2==0:continue # Mobius sum is a 0/1 indicator pointwise
            rev=lambda x:int(format(x,f'0{n}b')[::-1],2)
            images={(u,v),(rev(u),rev(v))}
            if sw:images|={(y,x) for x,y in images}
            for x,y in sorted(images):pred=xor(pred,miss(x,y))
        return pred
    cumul={}
    def emit(b,c,p,packet):cumul[b,c,p]=lift(packet)
    old,_=kernel(g,P,emit);states={}
    for p,i,j in product(range(2),repeat=3):
        b=a+i;c=b+j;f=lambda b,c:cumul.get((b,c,p),0)
        state=reduce(AND,[valid,disj if p else 1,f(b,c),NOT(f(b-1,c)),NOT(f(b,c-1))]);assert B.count(state)==old[p,i,j];states[p,i,j]=state
    out={}
    for mask,i,j in product(range(8),range(2),range(2)):
        p=mask&1;c=a+i+j;total=stay=0;st=states[p,i,j]
        for v in I if mask!=7 else ():
            T=AND(st,miss(v if mask&2 else 0,v if mask&4 else 0));total+=B.count(T)
            # Reject each independent (c+1)-set that uses the third new label.
            for J in range(4):
                if (J==3 and p) or J&(mask>>1):continue
                for x in L.get(c-J.bit_count(),[]):
                    if not x&v:T=AND(T,NOT(miss(x if J&1 else 0,x if J&2 else 0)))
            stay+=B.count(T)
        out[mask,f'{i}{j}0']=stay;out[mask,f'{i}{j}1']=total-stay
    return g,out

if __name__=='__main__':
    from ramsey_graded_twin_kernel import direct
    import csv,sys
    from pathlib import Path
    g,r=transfer();ref=direct(g);assert all(v==ref[3,m,p] for (m,p),v in r.items());print('cells',len(r),'total',sum(r.values()))
    for m in range(8):print(m,[r[m,f'{i:03b}'] for i in range(8)])
    if '--csv' in sys.argv:
        with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
            w=csv.writer(f);w.writerow(('positive_pair_mask','gain_path','labeled_count'));w.writerows((m,p,v) for (m,p),v in sorted(r.items()))
