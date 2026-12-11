"""Diagnostic: add upper bounds on future occupants of old monochromatic cliques."""
from itertools import combinations
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from check_guard_row_pairs import row_masks,trial,cliques


def loads(g):
    V=set(range(len(g)));rows=row_masks(g);labels=[];cost=[];constraints=[]
    for red,k,bound in [(True,1,13),(False,1,17),(True,2,4),(False,2,8),(False,3,3)]:
        for p in cliques(g,k,red):
            p=tuple(sorted(p));bits=sum(1<<i for i in p)
            n=len(set.intersection(*(g[i] if red else V-g[i]-{i} for i in p)))
            mask=np.array([s&bits==bits if red else s&bits==0 for s in rows]);
            if mask.any():
                labels.append((red,p));cost.append(bound-n);constraints.append(mask)
    return labels,np.array(cost),csr_matrix(np.array(constraints,dtype=float))

if __name__=='__main__':
    G,_=trial(17)
    for diff in ((1,4,6,8),(1,3,6,8)):
        g=[s&set(range(19)) for s in G[:19]]
        for i in diff:g[18]^={i};g[i]^={18}
        labels,c,A=loads(g);res=linprog(c,A_ub=-A.T,b_ub=-np.ones(A.shape[1]),method='highs');assert res.success
        terms=[(labels[i],round(x,4),c[i]) for i,x in enumerate(res.x) if x>1e-8];print(diff,res.fun,len(terms),terms[:12],flush=True)
