"""Derive candidate fresh contact types using only saturation and old pairs."""
from itertools import combinations
from check_local_square_double_return_36 import forward

def system():
    g,t=forward({i:{(i-1)%5,(i+1)%5} for i in range(5)},(0,1),None)
    V=set(g); blocks=[]
    for k in range(9):
        for row in combinations(sorted(V),k):
            B=set(row);D=V-B
            # Both same-colour neighbourhoods are cubic and triangle-free.
            if any(len(B&g[i])>3 for i in B) or any(len(D-g[i]-{i})>3 for i in D):continue
            if any(not any(j in g[i] for i,j in combinations(q,2)) for q in combinations(D,3)):continue
            blocks.append(B)
    keys=[()]+[(i,) for i in g]+list(combinations(g,2))
    quota=[9]+[8-len(g[i]) for i in g]+[4-int(j in g[i])-len(g[i]&g[j]) for i,j in combinations(g,2)]
    return g,t,blocks,keys,quota

if __name__=='__main__':
    import numpy as np
    from scipy.optimize import linprog
    g,t,B,K,q=system(); A=np.array([[set(k)<=b for b in B] for k in K],int)
    import sympy as sp
    from fractions import Fraction
    # Facial reduction: maximize mass outside the current support. Recover
    # an exact separating dual before discarding any column.
    missing=np.ones(len(B),bool)
    while True:
        z=linprog(-missing.astype(int),A_eq=A,b_eq=q); assert z.success
        hit=(z.x>1e-8)&missing
        if not hit.any():break
        missing &= ~hit
    M=sp.Matrix(A.tolist()); y=sp.Matrix([sp.Rational(str(Fraction(float(v)).limit_denominator(10000))) for v in z.eqlin.marginals]); rhs=sp.Matrix(q)
    assert y.dot(rhs)==0 and all(v<=-int(b) for v,b in zip(y.T*M,missing))
    ids=np.where(~missing)[0].tolist(); S=M[:,ids]; counts,params=S.gauss_jordan_solve(rhs); u,=params
    assert u in counts and 1-u in counts # integrality and nonnegativity leave only endpoints
    print(len(B),'local column types;',len(ids),'after exact separation; multiplicities:',set(counts))
    adj=sp.Matrix([[int(j in g[i]) for j in g] for i in g]); marks=[]
    for val in (0,1):
        ns=counts.subs(u,val);assert set(ns)=={0,1} and sum(ns)==9
        cols=[B[j] for j,n in zip(ids,ns) if n]; X=sp.Matrix([[int(i in b) for b in cols] for i in g]); ones=sp.ones(1,9)
        # Mixed block of H^2=4J+4I-H, plus the nine degree equations.
        C=ones.col_join(X).inv()*((8*ones-sp.ones(1,8)*X).col_join(4*sp.ones(8,9)-X-adj*X))
        H=adj.row_join(X).col_join(X.T.row_join(C)); assert H==H.T and set(C)=={0,1} and all(C[j,j]==0 for j in range(9))
        assert all(len({H[i,j] for i,j in combinations(s,2)})==2 for s in combinations(range(17),4))
        focal,=(b for b in cols if b&set(range(4))=={2,3});marks.append(t in focal)
    assert set(marks)=={True,False};print('Both endpoints complete by matrix inversion. Centre incidence separates them.')
