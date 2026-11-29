"""Record 2, deletion (0,2). Compare single-site axes with two-move behavior.
Train no coordinates on child verdicts: use 2 singleton demands, then verify the compatibility claims on old supports. Direct extension oracle last."""
from collections import Counter
from r37_conditional_axes import *

def run():
 V=[i for i in range(22) if i not in (0,2)];a=induce(decode(SRC.read_text().splitlines()[2]),V);G,f,D=compile_axes(a);L=sorted(options(a));X=list(map(f,L));allbits=(1<<len(G))-1
 bit=lambda i:1<<next(k for k,g in enumerate(G) if g>>V.index(i)&1)
 p,q=bit(16),bit(8);assert p in D and q in D and all(not (x&p and x&q) for x in X);assert all(x&bit(17) for x in X)
 types=[(int(bool(x&p)),int(bool(x&q))) for x in X];det=lambda s,t:s[0]*t[1]-s[1]*t[0]
 for i,x in enumerate(X):
    for j,y in enumerate(X):assert all((x|y)&d for d in D)==bool(det(types[i],types[j]))
 F=future(a,L);rows=[]
 for i,s in enumerate(L):
    row=[]
    for j,t in enumerate(L):
        for b in (0,1):
            v=not b and bool(det(types[i],types[j]));assert v==((t|b<<20) in F[s]);row.append(v)
    rows.append(tuple(row))
 print('types',Counter(types),'distinct verdict rows',len(set(rows)),'tested',len(L)**2*2,'legal',sum(map(sum,rows)))
 assert len(set(rows))==3
if __name__=='__main__':run()
