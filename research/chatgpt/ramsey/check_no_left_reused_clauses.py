"""Learn reusable sign requirements and replay each by unit propagation."""
from itertools import combinations
import json,sys
from pathlib import Path
from check_no_left_length_toggle import rows,pivot,name
FILE=Path(__file__).with_name('no_left_reused_clauses.json')

def instance():
    _,ns,t,c=rows()[6];assert (5,10) in c
    ids={e:i for i,e in enumerate(t,1)};src={};targets=[s*ids[x,16] for x,s in ((9,1),(5,-1),(8,-1),(10,-1),(11,1))]
    for q in combinations(ns,4):
        es=[e for e in combinations(q,2) if e!=pivot]
        for s in (1,-1):
            if not any(t[e]==(1 if s==1 else 2) for e in es):src.setdefault(tuple(s*ids[e] for e in es if not t[e]),q)
    return src,targets

def explain(db,line):
    f={-x:None for x in line}
    while True:
        n=len(f)
        for i,cl in db:
            if any(x in f for x in cl):continue
            us=[x for x in cl if -x not in f]
            if not us:
                need={i};todo=list(cl)
                while todo:
                    x=todo.pop();p=f[-x]
                    if p is not None and p[0] not in need:need.add(p[0]);todo.extend(y for y in p[1] if y!=-x)
                return sorted(need)
            if len(us)==1:f[us[0]]=(i,cl)
        if len(f)==n:return None

def generate(src,targets,order,solver):
    from pysat.solvers import Solver
    db=list(enumerate(src));start=len(db);deps={};goals=[]
    for x in order:
        with Solver(name=solver,bootstrap_with=[c for _,c in db]+[[-x]],with_proof=True) as s:
            assert not s.solve();lines=s.get_proof()
        for row in lines:
            if row.startswith('d'):continue
            cl=tuple(map(int,row.split()[:-1]));cl=tuple(dict.fromkeys((*cl,x)))
            if -x in cl:continue
            why=explain(db,cl)
            if why is None:continue
            i=len(db);deps[i]=why;db.append((i,cl))
            if cl==(x,):break
        if db[-1][1]!=(x,):
            why=explain(db,(x,));assert why is not None;i=len(db);deps[i]=why;db.append((i,(x,)))
        goals.append(db[-1][0])
    needed=set(goals)
    for i in reversed(deps):
        if i in needed:needed.update(deps[i])
    return [[list(db[i][1]),deps[i],i] for i in sorted(needed) if i>=start]

def verify(cert,src,targets):
    db=dict(enumerate(src));used=set();total=0
    for cl,why,i in cert:
        assert i not in db and why and all(k in db for k in why);assert explain([(k,db[k]) for k in why],cl) is not None
        used.update(why);total+=len(why);db[i]=tuple(cl)
    assert all((x,) in db.values() for x in targets)
    return len(used&set(range(len(src)))),len(cert),total

if __name__=='__main__':
    src,targets=instance()
    if '--build' in sys.argv:
        best=None
        for solver in ('g4','g3'):
            for order in (targets,targets[::-1],targets[2:]+targets[:2]):
                cert=generate(src,targets,order,solver);score=verify(cert,src,targets);print(solver,score,flush=True)
                if best is None or score[2]<best:FILE.write_text(json.dumps(cert,separators=(',',':'))+'\n');best=score[2]
    print('Stored proof:',verify(json.loads(FILE.read_text()),src,targets))
