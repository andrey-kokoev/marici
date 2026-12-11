"""Fit no continuations. Prove a cap directly from partial first-row pins,
leaving both future rows free. Minimize first-row assumptions against the
old clique bounds and budget, not against a table of classified rows."""
from check_minimum_release_batches import run,problem
from pysat.card import CardEnc
from itertools import combinations

def audit():
    g=run((3,5),False);F=set.intersection(*g[24:]);s,v=problem(g,3);s.append_formula(CardEnc.atmost([-v[i,28] for i in F],6,top_id=max(v.values())).clauses)
    with s:
        for clause in [[(12,0),(11,1)],[(12,0),(16,1),(5,0),(8,0)]]:
            a=[v[i,28]*(1 if b else -1) for i,b in clause];print('bound hypothesis',clause,not s.solve(assumptions=a),flush=True)
            for j in range(len(a)):print('release',clause[j],s.solve(assumptions=a[:j]+a[j+1:]),flush=True)
if __name__=='__main__':audit()
