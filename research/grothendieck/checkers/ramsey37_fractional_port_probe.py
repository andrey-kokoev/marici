"""Can single-obligation prices exclude four ports? Verify LP answers by rational inequalities."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path
import numpy as np
from scipy.optimize import linprog


def solve(code, pair=None, paired=False):
    n=ord(code[0])-63;bits=((ord(c)-63)>>k&1 for c in code[1:] for k in range(5,-1,-1));adj=[0]*n
    for j in range(n):
        for i in range(j):
            if next(bits):adj[i]|=1<<j;adj[j]|=1<<i
    ss=[0]
    for i,a in enumerate(adj):ss += [s|1<<i for s in ss if not s&a]
    rows=[s for s in ss if all(s>>i&1 or s&a for i,a in enumerate(adj))]
    Q=[q for q in ss if q.bit_count()==5 or (q.bit_count() in (3,4) and (pair is None or q in pair))];bud=[6-q.bit_count() for q in Q]
    A=np.array([[int(s&q==0) for s in rows] for q in Q])
    if paired:
        # Across the six pairs in a four-port family, each single miss occurs
        # three times, and simultaneous misses occur at most choose(b,2) times.
        m5=[sum(1<<i for i,q in enumerate(Q) if q.bit_count()==5 and not q&s) for s in rows]
        I,J=zip(*[(i,j) for i,j in combinations_with_replacement(range(len(rows)),2) if not m5[i]&m5[j]])
        A=np.vstack((A[:,I]+A[:,J], A[:,I]*A[:,J]));bud=[3*b for b in bud]+[b*(b-1)//2 for b in bud]
    target=6 if paired else 4
    r=linprog(-np.ones(A.shape[1]),A_ub=A,b_ub=bud,method='highs');assert r.success
    rational=lambda xs:[F(float(x)).limit_denominator(10**7) for x in xs];X=rational(r.x);Y=rational(-r.ineqlin.marginals)
    # Only an exact feasible four-port mixture or a strict exact upper certificate is needed.
    active=[(i,x) for i,x in enumerate(X) if x];dual=[(i,y) for i,y in enumerate(Y) if y]
    if sum(X)>=target and all(x>=0 for x in X) and all(sum(int(a[i])*x for i,x in active)<=b for a,b in zip(A,bud)):
        return 'fractionally feasible',str(sum(X))
    assert all(y>=0 for y in Y) and all(sum(int(a[i])*y for i,y in dual)>=1 for a in A.T)
    score=sum(y*b for y,b in zip(Y,bud));return 'certified upper bound',str(score)

if __name__=='__main__':
    codes=(Path(__file__).resolve().parents[2]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6').read_text().splitlines()
    pairs=[[(7,11,13,16),(9,14,15,16)],[(7,12,14,16),(9,10,15,16)]]
    for i,c in enumerate(codes,1):
        if i<=2: print(i,'named pair',solve(c,{sum(1<<v for v in q) for q in pairs[i-1]}),flush=True)
        print(i,'all',solve(c),flush=True)
        print(i,'all pair budgets',solve(c,paired=True),flush=True)
