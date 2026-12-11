"""Pair rule: a marked-length contact toggles signs on specified pairs.
Only contacts visible by the current fan are used, except the first-fan bit.
"""
from itertools import combinations
from pathlib import Path
import json,sys
from check_no_left_short_rule import NAMES
from check_hinge_pivots import family

FILE=Path(__file__).with_name('no_left_length_toggles.json');pivot=(4,9);first=(4,5)
def name(e):return 'first sign positive' if e==(-1,5) else '/'.join(NAMES[i] for i in e[:2])+('=QR' if len(e)==3 else '')

def rows():
    def metric(p,g):
        sites=list(p)+[g(h,x) for h in range(3) for x in p];sq=lambda a,b:sum((x[0]-y[0])**2 for x,y in zip(a,b))
        contacts={e for e in combinations(range(20),2) if sq(*(sites[j] for j in e))==sq(p[0],p[1])}
        # SN=QR only at the included midpoint: lengths 1 and 2-k here.
        if sq(p[3],p[4])==sq(p[1],p[2]):contacts.add((3,4,1))
        return ((8,10) in contacts or (10,15) in contacts),contacts
    out=[]
    for (bit,contacts),(r,n,idx) in family((0,1,2),tag=metric):
        es=list(combinations(range(n),2));ns=list(range(5))+[None]*(n-5)
        for h in range(3):
            for j in range(5):
                i=idx[0,j,h]
                if i is not None:
                    b=es[i][1];ns[b]=ns[b] if ns[b] is not None else 5+5*h+j
        t={(ns[a],ns[b]):o for (a,b),o in zip(es,r)};assert t[first]==0
        out.append((bit,ns,t,{f for f in contacts if f[:2] in t}|({(-1,5)} if bit else set())))
    return out

def fit(rs):
    from pysat.solvers import Solver
    ids={};cs=[];opts={};gates=[]
    def v(k):return ids.setdefault(k,len(ids)+1)
    for e in sorted(set.union(*(set(t) for _,_,t,_ in rs))):
        ri=[i for i,(_,_,t,_) in enumerate(rs) if t.get(e)==0]
        if not ri or e in (pivot,first):continue
        seen=set();opts[e]=[]
        for f in sorted(set.union(*(rs[i][3] for i in ri)),key=lambda f:(len(f),not bool(set(e)&set(f[:2])),f)):
            if f[1]>e[1]:continue
            vec=tuple(f in rs[i][3] for i in ri)
            if len(set(vec))==1 or vec in seen:continue
            seen.add(vec);opts[e].append(f);gates.append(v(('toggle',e,f)))
    for i,(bit,ns,t,contacts) in enumerate(rs):
        for e,o in t.items():
            z=v((i,e))
            if o or e==first:cs.append([z if o==1 or (not o and bit) else -z]);continue
            if e==pivot:continue
            prev=v(('base',e))
            for f in opts[e]:
                if f not in contacts:continue
                x=v(('toggle',e,f));w=v((i,e,f));cs.extend(([prev,x,-w],[-prev,-x,-w],[prev,-x,w],[-prev,x,w]));prev=w
            cs.extend(([-z,prev],[z,-prev]))
        for q in combinations(ns,4):
            zz=[v((i,f)) for f in combinations(q,2) if f!=pivot];cs.extend([zz,[-a for a in zz]])
    with Solver(name='g4',bootstrap_with=cs) as s:
        assert s.solve();off=[]
        for x in reversed(gates):
            if s.solve(assumptions=[*off,-x]):off.append(-x)
        assert s.solve(assumptions=off);m=set(s.get_model())
    return {'positive':[name(e) for e in opts if v(('base',e)) in m], 'toggles':{name(e):[name(f) for f in ff if v(('toggle',e,f)) in m] for e,ff in opts.items() if any(v(('toggle',e,f)) in m for f in ff)}}


def check(building):
    rs=rows()
    if building:FILE.write_text(json.dumps(fit(rs),indent=1)+'\n')
    rule=json.loads(FILE.read_text());ts=rule['toggles'];pos=set(rule['positive'])
    for bit,ns,t,contacts in rs:
        values={}
        for e,o in t.items():
            visible={name(f) for f in contacts if f[1]<=e[1]};sign=bit if e==first else ((name(e) in pos) ^ (len(visible.intersection(ts.get(name(e),[])))%2))
            values[e]=o or (1 if sign else 2)
        assert not t[pivot]
        for q in combinations(ns,4):assert {values[e] for e in combinations(q,2) if e!=pivot}=={1,2}
    print(len(rs),'classes;',len(ts),'responsive pairs;',len(set.union(*(set(s) for s in ts.values()))),'distinct contact triggers;',sum(map(len,ts.values())),'toggle incidences')

if __name__=='__main__':check('--build' in sys.argv)
