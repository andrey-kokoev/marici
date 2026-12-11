"""Can both source mirrors use the same seed in a top column?"""
from itertools import product,combinations
from pysat.solvers import Solver
from check_no_left_top_signs import data,pivot,name
from check_no_left_short_rule import NAMES


def solve(rows,group,mode,report=False):
    ids={};cs=[];options={}
    def var(k):return ids.setdefault(k,len(ids)+1)
    for i,(ns,t) in enumerate(rows):
        star=tuple(t[1,k]==1 for k in (10,11,14))
        for e,v in t.items():
            x,j=e
            if not v and x<5 and j>=15:v=t[0,x] if j==15 else 1 if j==17 and not all(star) else 3-t[0,x]
            if v:cs.append([var((i,e))*(1 if v==1 else -1)])
        for q in combinations(ns,4):
            es=[var((i,e)) for e in combinations(q,2) if e!=pivot];cs.extend([es,[-x for x in es]])
        for j in (15,16,17):
            key=group(i,star,j);opts=options.setdefault(key,{})
            for seed in range(5):
                for a,b in product(('copy','reverse','+','-'),repeat=2):
                    if mode==0 and a!=b:continue
                    if mode<2 and (a in '+-' or b in '+-'):continue
                    h=opts.setdefault((seed,a,b),var(('choice',key,seed,a,b)))
                    for e,v in t.items():
                        x,y=e
                        if v or y!=j or not 5<=x<15:continue
                        op=a if x<10 else b
                        if op not in '+-' and not t[seed,x]:cs.append([-h]);continue
                        pos=op=='+' if op in '+-' else (t[seed,x]==1)^(op=='reverse')
                        cs.append([-h,var((i,e))*(1 if pos else -1)])
    for opts in options.values():cs.append(list(opts.values()))
    with Solver(name='g4',bootstrap_with=cs) as s:
        if not s.solve():return False
        if report:
            m=set(s.get_model());print({k:next(o for o,h in opts.items() if h in m) for k,opts in options.items()})
        return True

def generic_witness(row):
    ns,t=row;assert all(t[1,k]==1 for k in (10,11,14));old=[x for x in ns if x<15]
    for j in (16,17):
        ok=set()
        for k,a,b in product(range(5),range(4),range(4)):
            f=dict(t)
            for x in old:
                if f[x,j]:continue
                if x<5:f[x,j]=3-t[0,x];continue
                v=t[k,x];op=a if x<10 else b
                if not v and op<2:break
                f[x,j]=(v,3-v,1,2)[op]
            else:
                if all({f[e] for e in combinations((*q,j),2) if e!=pivot}=={1,2} for q in combinations(old,3)):
                    ok.add((k,a,b));assert f[10,j]==f[11,j]==1
        assert ok=={(3,1,1),(3,1,2)}
    assert t[10,11]==t[16,17]==1
    print('Generic obstruction: dP,dQ,tQ,tR would have only positive signs.')

if __name__=='__main__':
    rows=data();generic_witness(rows[1])
    for mode in range(3):
        print('mode',mode,'failed rows',[i for i,r in enumerate(rows) if not solve([r],lambda i,s,j:j,mode)],flush=True)
        print('shared by star:',solve(rows,lambda i,s,j:(s,j),mode),flush=True)
