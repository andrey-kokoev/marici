"""Rule out a shared seed by equality of signs, without listing instructions."""
from itertools import combinations
from pysat.solvers import Solver
from check_no_left_length_toggle import rows,pivot


def run(incident=1):
    _,ns,t,c=rows()[6];assert (5,10) in c
    ids={};cs=[]
    def v(key):return ids.setdefault(key,len(ids)+1)
    def diff(e,f):
        a,b=v(e),v(f);z=v(('diff',e,f));cs.extend(([-a,-b,-z],[a,b,-z],[-a,b,z],[a,-b,z]));return z
    for e,s in t.items():
        if s:cs.append([v(e)*(incident if e in ((15,16),(16,17)) else 1 if s==1 else -1)])
    for q in combinations(ns,4):
        es=[v(e) for e in combinations(q,2) if e!=pivot];cs.extend((es,[-x for x in es]))
    for k in range(5):
        tests=[];clauses=cs.copy()
        for sites in ((5,8,9),(10,11,14)):
            assert all(not t[x,16] for x in sites)
            for x,y in combinations(sites,2):
                out=diff((x,16),(y,16));h=v(('test',k,x,y));tests.append((x,y,h))
                if k==4 and sites[0]==5:cs.append([-h,-out])
                else:cs.append([-h,-out,diff((k,x),(k,y))])
        with Solver(name='g4',bootstrap_with=cs) as sat:
            if not sat.solve():print('Four-site constraints alone exclude incident signs',incident,incident);return
            chosen=next(ss for n in range(7) for ss in combinations(tests,n) if not sat.solve(assumptions=[z for _,_,z in ss]))
            if len(chosen)!=1:print('PQRSN'[k],'joint tests',chosen);cs=clauses;continue
            x,y,_=chosen[0];print('PQRSN'[k],(x,y),[(e,[s for s in (1,-1) if sat.solve(assumptions=[s*v(e)])]) for e in ((k,x),(k,y),(x,16),(y,16))]);
        cs=clauses

if __name__=='__main__':
    run();run(-1)
