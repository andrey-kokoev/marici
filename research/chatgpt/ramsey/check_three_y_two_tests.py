"""Two further clique tests suffice on each legal 23 with three hits at y.
Static certificates: generation by search is not needed for verification.
Run with uv run --offline --no-project --with python-sat python -B.
"""
from itertools import combinations
from search_free_quartet import formula
from check_double_cap_neutrals import y_frame,constraints
from check_preparation_rigidity import certified_unsat


# Vertices after the fixed frame are named by side at p, then by trace
# on the original thirteen. Each line is a pair of possible failed tests
# (add 23 to both). A triangle yields a first four; a quartet a second five.
PAIRS={
 (True,0): [((7,15,20),(14,20,21,22)),((4,16,20),(13,16,17,19)),
            ((4,16,18),(13,16,17,20))],
 (True,1): [((7,15,16),(13,15,21,22)),((1,15,18),(13,15,17,21)),
            ((4,15,17,20),(13,19,21,22))],
 (False,0): [],
 (False,1): [((1,15,20),(13,15,17,21)),((1,15,18),(13,15,17,21)),
             ((0,16,21),(13,16,17,20)),((0,16,18),(13,16,17,20))]}


def certificate(hit,t):
    f=y_frame()
    if hit is not None:f[12,14]=hit
    for j in range(18,23):f[13,j]=j<18+t;f[14,j]=False
    # A counterexample has no fixed quartet. For t=2 it suffices to
    # refute avoidance of quartets containing either p or y.
    return proof(f,[j for j in range(18,22) if j!=17+t],PAIRS.get((hit,t),[]),{13,14} if t==2 else None)


def proof(f,ordered,pairs,anchors):
    C,I,D=formula(f,anchors);a=max(abs(i) for c in C for i in c)
    for j in ordered:
        guard=[]
        for i in range(13):
            u,v=I[i,j],I[i,j+1];C.append(guard+[-u,v]);a+=1
            C.extend([guard+[u,v,a],guard+[-u,-v,a]]);guard=[-a]
    L=[cl for cl,w in constraints(range(24),f) if w[-1]==23 and w[1]<15]
    for pair in pairs:
        # If both cliques exist in the host, some ONE admissible row must
        # avoid both to refute this pair. No links between alternative rows.
        guard=[]
        for q in pair:
            first=len(q)==3
            for e in combinations(q,2):
                if e in f:assert f[e]==first
                else:guard.append((-1 if first else 1)*I[e])
        d={(i,23):a+i+1 for i in range(23)};a+=23;ids={**I,**d}
        C.extend([[(1 if b else -1)*ids[e] for e,b in cl] for cl in L])
        for q in pair:C.append(guard+[(-1 if len(q)==3 else 1)*d[i,23] for i in q])
    return certified_unsat(C)

if __name__=='__main__':
    for hit,t in [(True,0),(True,1),(False,0),(False,1),(None,2)]:
        print('12 hit',hit,'p hits',t,'RUP additions',certificate(hit,t),flush=True)
