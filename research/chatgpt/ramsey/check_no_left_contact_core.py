"""Extract an observation core for the single-column shared-seed obstruction."""
from itertools import product,combinations
from pysat.solvers import Solver
from check_no_left_length_toggle import rows,name,pivot

def instance():
    _,ns,t,c=rows()[6];assert (5,10) in c
    ids={};clauses=[];groups={}
    def var(k):return ids.setdefault(k,len(ids)+1)
    def group(k,cl):
        h=groups.setdefault(k,var(('on',k)));clauses.append([-h,*cl])
    candidates=[]
    for e,v in t.items():
        if v:group(('obs',e),[var(e)*(1 if v==1 else -1)])
    for q in combinations(ns,4):
        vs=[var(e) for e in combinations(q,2) if e!=pivot];group(('four',q),vs);group(('four',q),[-x for x in vs])
    for k,a,b in product(range(5),range(4),range(4)):
        h=var(('candidate',k,a,b));candidates.append(h)
        for x in ns:
            if not 5<=x<15 or t[x,16]:continue
            op=a if x<10 else b;y=var((x,16));s=var((k,x))
            if op>=2:clauses.append([-h,y if op==2 else -y])
            elif (k,x)==pivot:clauses.append([-h])
            else:
                if op:s=-s
                clauses.extend(([-h,-s,y],[-h,s,-y]))
    clauses.append(candidates)
    return ns,t,clauses,groups,var

def core():
    ns,t,clauses,groups,var=instance()
    with Solver(name='g4',bootstrap_with=clauses) as sat:
        def shrink(keys):
            assert not sat.solve(assumptions=[groups[k] for k in keys]);used=set(sat.get_core());return [k for k in keys if groups[k] in used]
        full=list(groups);obs=[k for k in full if k[0]=='obs'];critical=[]
        for k in obs:
            if sat.solve(assumptions=[groups[z] for z in full if z!=k]):
                critical.append(k[1]);m=set(sat.get_model());val=lambda e:1 if var(e) in m else 2
                assert all(val(e)==v for e,v in t.items() if v and e!=k[1]);assert val(k[1])!=t[k[1]]
                for q in combinations(ns,4):assert {val(e) for e in combinations(q,2) if e!=pivot}=={1,2}
                if k[1]==(5,10):
                    w=next((s,a,b) for s,a,b in product(range(5),range(4),range(4)) if var(('candidate',s,a,b)) in m);print('Contact release witness (seed,right,slanted):',w)
        print('Single releases that permit a shared seed:',len(critical),'of',len(obs),[name(e) for e in critical]);
        ks=[k for k in full if k[0]=='four' or k[1] in critical];print('Critical observations suffice:',not sat.solve(assumptions=[groups[k] for k in ks]))
        minimal=full.copy()
        for k in obs:
            if k[1] not in critical and not sat.solve(assumptions=[groups[z] for z in minimal if z!=k]):minimal.remove(k)
        kept=[e for kind,e in minimal if kind=='obs'];print('Sufficient observation set:',len(kept),'omits',[name(e) for _,e in obs if e not in kept]);
        keys=shrink(minimal)
        for k in list(keys):
            if k in keys and not sat.solve(assumptions=[groups[z] for z in keys if z!=k]):keys=shrink([z for z in keys if z!=k])
        for typ in ('obs','four'):
            sub=[e for kind,e in keys if kind==typ];print(typ,len(sub),sub)
    return keys
if __name__=='__main__':core()
