"""Test unit propagation and short case splits for the forced top signs."""
from itertools import combinations
from check_no_left_length_toggle import rows,pivot,name

def run():
    _,ns,t,c=rows()[6];qs=[(q,[e for e in combinations(q,2) if e!=pivot]) for q in combinations(ns,4)]
    def propagate(f):
        trace=[]
        while True:
            size=len(trace)
            for q,es in qs:
                vs={f.get(e,0) for e in es}
                if vs in ({1},{2}):return trace,q
                if len(vs)!=2 or 0 not in vs:continue
                missing=[e for e in es if not f.get(e)]
                if len(missing)==1:
                    e=missing[0];f[e]=3-sum(vs);trace.append((e,q))
            if len(trace)==size:return trace,None
    base={e:v for e,v in t.items() if v};targets=[(x,16) for x in (5,8,9,10,11)]
    def explain(trace,q):
        used=set(combinations(q,2));out=[]
        for e,p in reversed(trace):
            if e in used:out.append((e,p));used.update(combinations(p,2))
        return out[::-1]
    f=base.copy();tr,_=propagate(f);print('Initial deductions:',len(tr),[(name(e),f.get(e)) for e in targets]);
    for x,s in ((9,1),(5,2),(8,2),(10,2),(11,1)):
        e=x,16
        f={**base,e:3-s};tr,q=propagate(f)
        if q:print(name(e),'unit contradiction',explain(tr,q),q);base[e]=s;continue
        best=None
        for h in t:
            if h in f or h==pivot:continue
            bs=[]
            for v in (1,2):
                g={**f,h:v};more,q=propagate(g)
                if not q:break
                bs.append((explain(tr+more,q),q))
            if len(bs)==2:
                score=sum(len(a)+1 for a,b in bs)
                if not best or score<best[0]:best=(score,h,bs)
        print(name(e),'best single split',best)
        if best:base[e]=s
if __name__=='__main__':run()
