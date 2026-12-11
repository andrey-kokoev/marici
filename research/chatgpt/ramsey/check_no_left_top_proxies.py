"""Test a local copying rule: replace a top site by an earlier proxy site."""
from itertools import combinations,product
from pysat.solvers import Solver
from check_no_left_top_signs import data,pivot,name
from check_no_left_short_rule import NAMES

def run():
    rows=data();ids={};cs=[];opts={};switches={}
    def var(k):return ids.setdefault(k,len(ids)+1)
    for i,(ns,t) in enumerate(rows):
        for e,v in t.items():
            if v:cs.append([var((i,e))*(1 if v==1 else -1)])
        for q in combinations(ns,4):
            a=[var((i,e)) for e in combinations(q,2) if e!=pivot];cs+= [a,[-x for x in a]]
    for block,j in product(range(3),range(15,18)):
        targets=[(i,e) for i,(_,t) in enumerate(rows) for e in t if not t[e] and e[1]==j and e[0]//5==block];seen=set();opts[block,j]=[]
        for k,rev in product([None]+[x for x in range(15) if x in rows[0][0]],(False,True)):
            a=[]
            for i,(x,_) in targets:
                t=rows[i][1];v=2 if k is None else t.get(tuple(sorted((k,x))),0)
                if not v:break
                a.append((v==1)^rev)
            else:
                if tuple(a) in seen:continue
                seen.add(tuple(a));z=var(('proxy',block,j,k,rev));opts[block,j].append((z,k,rev));cs.extend([-z,var((i,e))*(1 if v else -1)] for (i,e),v in zip(targets,a))
        h=var(('use',block,j));switches[block,j]=h;cs.append([-h]+[z for z,_,_ in opts[block,j]])
    # Non-proxy groups still have to be functions of the Q-star, not of the class.
    for i,j in combinations(range(len(rows)),2):
        a,b=rows[i][1],rows[j][1];ks=[(1,k) for k in (10,11,14)]
        if any(a[k]!=b[k] for k in ks):continue
        for e in a.keys()&b.keys():
            if e[1]<15 or a[e] or b[e]:continue
            x,y=var((i,e)),var((j,e));cs.extend(([-x,y],[x,-y]))
    # A proxy must also give a star-dependent result, not just a valid completion.
    with Solver(name='g4',bootstrap_with=cs) as s:
        for n in range(9,-1,-1):
            for bs in combinations(switches,n):
                if s.solve(assumptions=[switches[b] for b in bs]):
                    m=set(s.get_model());print('maximum',n)
                    for b in bs:
                        _,k,r=next(o for o in opts[b] if o[0] in m);print(b[0],NAMES[b[1]],NAMES[k] if k is not None else 'negative',r)
                    return

def check_seed():
    import json
    from check_no_left_top_signs import FILE
    rule=json.loads(FILE.with_name('no_left_top_star.json').read_text())
    for ns,t in data():
        p=''.join('+' if t[1,j]==1 else '-' for j in (10,11,14));out=t.copy()
        for (i,j),v in t.items():
            if v or (i,j)==pivot:continue
            if i<5 and j>=15:
                assert i and t[0,i] and j in (15,16,17)
                out[i,j]=t[0,i] if j==15 else 1 if j==17 and '-' in p else 3-t[0,i]
            else:out[i,j]=1 if name((i,j)) in rule[p] else 2
        for q in combinations(ns,4):assert {out[e] for e in combinations(q,2) if e!=pivot}=={1,2}
    print('Seed-to-top rule verified.')

if __name__=='__main__':
    import sys
    check_seed()
    if '--audit' in sys.argv:run()
