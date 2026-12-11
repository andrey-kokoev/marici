"""Find unions of regions bounded by the three mirror-frame lines."""
from itertools import product
from check_no_left_top_line_cells import run

def fit(groups,j):
    from pysat.examples.rc2 import RC2
    from pysat.formula import WCNF
    pats=[(next((i+1 for i,x in enumerate(tag) if x),0),s[:3],bool(v)) for (col,tag),pair in groups.items() if col==j for v,pts in enumerate(pair) for s in pts];tags=set(t for t,_,_ in pats);goal={(t,s) for t,s,v in pats if v};opts={}
    for masks in product(range(1,8),repeat=3):
        hits=[(t,s,v) for t,s,v in pats if all(mask&(1<<(x+1)) for mask,x in zip(masks,s))];bad={t for t,s,v in hits if not v};good={t for t,s,v in hits if v}-bad
        for cut in [good,tags-bad]:
            pts=frozenset((t,s) for t,s,v in hits if t in cut);cost=1+sum(mask!=7 for mask in masks)+(0 if cut==tags else 1+min(len(cut),len(tags-cut)))
            if pts and (pts not in opts or opts[pts][0]>cost):opts[pts]=(cost,masks,cut)
    w=WCNF();opts=list(opts.items());
    for p in goal:w.append([i for i,(pts,_) in enumerate(opts,1) if p in pts])
    for i,(_,v) in enumerate(opts,1):w.append([-i],weight=v[0])
    with RC2(w) as s:
        m=set(s.compute());print(j,[(v[1],sorted(v[2])) for i,(_,v) in enumerate(opts,1) if i in m])

def positive(j,tag,a,b,c):
    p,s,n,m,t=tag;hit=any(tag)
    if j==15:
        return (a==0 and b<0) or (not (s or n or t) and b<=0 and c<=0) or ((s or n or m or t) and a<0 and b!=0 and c<=0)
    assert j==17
    return ((a>0 and (b==0 or c<0 or (hit and c>0))) or (hit and a>=0 and b<=0) or (not hit and a<0 and c!=0) or (not (s or t) and b>0 and c==0))

if __name__=='__main__':
    import sys
    g=run(False,True,positive)
    if '--fit' in sys.argv:fit(g,15);fit(g,17)
