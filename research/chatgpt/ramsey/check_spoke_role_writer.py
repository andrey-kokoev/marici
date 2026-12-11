"""Check the spoke 28->30 handoff with only the chart and seat columns.
No unpinned old edge is read in the constraints. Test the four first-row
promises and the fixed companion directly against all allowed completions."""
from itertools import combinations as K
from pysat.solvers import Solver
from pysat.card import CardEnc
from check_release_shadow_triangles import run

g=run((3,5),False);V=set(range(28));roles={8,12,1,7,17,18,*range(19,28)};F=set.intersection(*g[24:]);anchors={9,18,21,23};y={0,1,2,3,4,6,10,13,14,15,16,17,19,24,25};v={e:i for i,e in enumerate((e for e in K(range(28),2) if not roles.intersection(e)),1)};pins={e:j in g[i] for e in K(range(28),2) for i,j in [e] if e not in v};x={i:len(v)+i+1 for i in V};old=[];row=[]
def mono(q,b):
    es=list(K(sorted(q),2));return None if any(pins[e]!=b for e in es if e in pins) else [(1 if b else -1)*v[e] for e in es if e in v]
for n,k,b in [(24,4,True),(28,5,True),(28,5,False)]:
    for q in K(range(n),k):
        a=mono(q,b)
        if a is not None:old.append([-l for l in a])
for q in K(range(28),4):
    for b in (True,False):
        a=mono(q,b)
        if a is not None:row.append([-l for l in a]+[(-1 if b else 1)*x[i] for i in q])
def synth(core,old_solver):
    # Every triple left after removing the promised contacts must be hit
    # unless the retained columns themselves exhibit a first edge.
    fixed=[[i+1 for i in q] for q in K(sorted(V-core),3) if mono(q,False) is not None];fixed+=[[26,27]];fixed+=CardEnc.atmost([-i-1 for i in F],7,top_id=28).clauses
    checks={b:[] for b in (False,True)}
    for q in K(range(28),4):
        for b in (False,True):
            if b and q[-1]<24:continue  # no old first four at 24
            a=mono(q,b)
            if a is not None:checks[b].append((frozenset(q),a))
    cache={};passes=0
    with Solver(name='cadical195',bootstrap_with=fixed) as s:
        while s.solve():
            passes+=1;m=set(s.get_model());r={i for i in V if i+1 in m};cuts=[]
            for b in checks:
                for q,a in checks[b]:
                    if not q<=(r if b else V-r):continue
                    k=tuple(a)
                    if k not in cache:cache[k]=old_solver.solve(assumptions=a)
                    if cache[k]:cuts.append([(i+1)*(-1 if b else 1) for i in q])
            if not cuts:return r,passes
            s.append_formula(cuts)
    raise AssertionError('no writer')

def audit():
    with Solver(name='cadical195',bootstrap_with=old+row+CardEnc.atmost([-x[i] for i in F],6,top_id=max(x.values())).clauses) as s:
        assert s.solve();core={i for i in sorted(V) if not s.solve(assumptions=[-x[i]])};assert anchors<=core;print('forced core',sorted(core),flush=True)
    with Solver(name='cadical195',bootstrap_with=old) as s:
        auto,n=synth(core,s);print('synthesized writer',sorted(auto),'cost',len(F-auto),'rounds',n,flush=True)
        for name,A,k,b in [('Y first',y,4,True),('Y second',V-y,4,False),('joint second',V-y-anchors,3,False)]:
            cases=[(q,a) for q in K(sorted(A),k) if (a:=mono(q,b)) is not None];esc=[q for q,a in cases if s.solve(assumptions=a)];print(name,'after pins',len(cases),'possible bad sets',esc,flush=True)
if __name__=='__main__':audit()
