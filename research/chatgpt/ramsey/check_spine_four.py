"""Can all four tests at a missed triple be necessary on the same 23?
Run with python-sat. Use the repository's drat-checker release build for S=14.
Usage: python -B check_spine_four.py [S|T|none] [old label ...]
"""
from itertools import combinations
from check_double_cap_neutrals import base,matrix,constraints
from check_preparation_rigidity import certified_unsat


def formula(S,T):
    f=matrix(base()[0]);f[7,14]=False;assert f[12,14]
    for q,b in [(S,False),(T,True)]:
        for e in combinations(sorted(q),2):assert f.get(e,b)==b;f[e]=b
    for i in S:
        for j in T:
            e=tuple(sorted((i,j)));assert not f.get(e,False);f[e]=False
    V=range(23);I={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e not in f)};aux=len(I)
    def enc(cl,ids):return [(1 if b else -1)*ids[e] for e,b in cl]
    C=[enc(cl,I) for cl,w in constraints(V,f)]
    for group in (S,T,tuple(i for i in V[15:] if i not in S+T)):
        late=sorted(j for j in group if j>=15)
        for j,k in zip(late,late[1:]):
            guard=[]
            for i in (13,14,*range(13)):
                if (i,j) in f or (i,k) in f:
                    assert f[i,j]==f[i,k];continue
                a,b=I[i,j],I[i,k];aux+=1
                C.extend([guard+[-a,b],guard+[a,b,aux],guard+[-a,-b,aux]]);guard=[-aux]
    for drop in (*T,None):
        # A separate trial that defeats the other three tests. Its host,
        # but none of its free row bits, is shared with the other trials.
        r={**{(j,23):False for j in S},**{(j,23):j!=drop for j in T}}
        ids=I.copy()
        for i in V:
            if (i,23) not in r:aux+=1;ids[i,23]=aux
        C.extend(enc(cl,ids) for cl,w in constraints(range(24),{**f,**r}) if w[-1]==23 and w[1]<15)
    return C


def check(S,T):
    C=formula(S,T)
    if S[0]!=14:return certified_unsat(C)
    return certified_drat(C)


def certified_drat(C):
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from subprocess import run
    from pysat.solvers import Solver
    with Solver(name='cadical195',bootstrap_with=C,with_proof=True) as s:
        assert not s.solve();trace=s.get_proof()
    with TemporaryDirectory() as d:
        cnf=Path(d)/'host.cnf';drat=cnf.with_suffix('.drat')
        cnf.write_text(f'p cnf {max(abs(i) for c in C for i in c)} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in C))
        drat.write_text('\n'.join(trace)+'\n');del trace
        run([str(Path(__file__).resolve().parent/'drat-checker/target/release/ramsey-drat-checker'),str(cnf),str(drat)],check=True)
    return 'DRAT verified'


def placements(tag=None,labels=range(15)):
    if tag in (None,'none'):yield (15,16,17),(18,19,20)
    for i in labels:
        if tag in (None,'S'):yield (i,15,16),(17,18,19)
        if tag in (None,'T'):yield (15,16,17),(i,18,19)

def sharp_control():
    from check_three_necessary import host,TRIALS,check as lower_bound
    from check_companion_side_growth import implications
    lower_bound();f=host();S=(15,17,22);T=(12,18,20);E=[(i,23) for i in range(23)]
    assert all(not f[e] for e in combinations(S,2)) and all(f[e] for e in combinations(T,2))
    assert all(not f[tuple(sorted((s,t)))] for s in S for t in T)
    L=[(cl,w) for cl,w in constraints(range(24),f) if w[1]<15];known={}
    for i,b in [(15,False),(17,False),(22,False),(12,True)]:
        assert implications(L,E,{**known,(i,23):not b}) is None;known[i,23]=b
    assert [{i for i in T if i in r} for r in TRIALS]==[{12,18},{12,20},set(T)]
    assert all(set(S).isdisjoint(r) for r in TRIALS)
    print('All four tests outside the starting set; exactly the miss at 12 is redundant.')


if __name__=='__main__':
    import sys
    sharp_control()
    for S,T in placements(sys.argv[1] if len(sys.argv)>1 else None,map(int,sys.argv[2:]) if len(sys.argv)>2 else range(15)):
        print(S,T,check(S,T),flush=True)
