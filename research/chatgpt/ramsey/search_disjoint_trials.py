"""Optional discovery search for check_three_necessary.py. Two trial rows
pass all first-four tests. A third passes all second-five tests. Require
that no second five fails on both of the first two rows. Only the order-23
host is shared: the trial rows are not simultaneous extensions.
"""
from itertools import combinations
from check_double_cap_neutrals import constraints,base,matrix
from pysat.solvers import Solver


def search():
    f=matrix(base()[0]);f[7,14]=False;V=range(23)
    for j in range(15,23):f[14,j]=j==15;f[13,j]=j in (16,17)
    I={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e not in f)}
    def encode(cl,d):return [(1 if b else -1)*d[e] for e,b in cl]
    C=[encode(cl,I) for cl,w in constraints(V,f)];a=len(I)
    for j in (16,18,19,20,21):
        guard=[]
        for i in range(13):
            u,v=I[i,j],I[i,j+1];C.append(guard+[-u,v]);a+=1
            C.extend([guard+[u,v,a],guard+[-u,-v,a]]);guard=[-a]
    L=[(cl,w) for cl,w in constraints(range(24),f) if w[-1]==23];D=[]
    for k in range(3):
        d={(i,23):a+i+1 for i in V};a+=23;D.append(d);ids={**I,**d}
        C.extend(encode(cl,ids) for cl,w in L if w[1]<15)
    for k,d in enumerate(D):
        ids={**I,**d};C.extend(encode(cl,ids) for cl,w in L if w[1]>=15 and len(w)==(4 if k<2 else 5))
    for cl,w in L:
        if w[1]<15:continue
        joined=encode(cl,{**I,**D[0]});joined.extend((1 if b else -1)*D[1][h] for h,b in cl if h[-1]==23)
        C.append(joined)
    with Solver(name='cadical195',bootstrap_with=C) as s:
        assert s.solve();m=set(s.get_model())
    F={**f,**{e:i in m for e,i in I.items()}}
    print('host:',[tuple(i for i in range(j) if F[i,j]) for j in V[15:]])
    print('trials:',[tuple(i for i in V if d[i,23] in m) for d in D])

if __name__=='__main__':search()
