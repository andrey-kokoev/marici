"""Use line incidence on seed preimages at tP and tR, not a named-pair table."""
from check_no_left_top_metric_tests import setup,BASE,EXTRA,FILE,combinations,pivot,name,json
from check_no_left_pga_top_strip import point,join,geom,k

def boundary(p,g):
    p=list(map(point,p));lines=[join(p[a],p[b]) for a,b in ((0,4),(1,2),(0,1),(4,3))]
    return [tuple(not (a*x+b*y+c) for a,b,c in lines) for x,y in p]

def pos(x,j,flags,tag):
    left,right,bottom,top=flags[x%5];end,side,far,mid,extra=tag;event=any(tag)
    if x<5:return bottom if j==15 else right and (event or not bottom)
    if x<10:
        if j==15:return left and (bottom or not (side or far or extra))
        return not event and left and top
    assert x<15
    if j==15:return side and right
    if not event:return bottom
    return top or ((end or far) and left)

def run():
    from check_hinge_pivots import family
    rs,fs=setup();rule=json.loads(FILE.read_text());num=0
    for (flags,_),(ns,t),c in zip(family((0,1,2),tag=boundary),rs,fs,strict=True):
        v=t.copy()
        for (x,j),o in t.items():
            if o or (x,j)==pivot:continue
            flags_at_site=tuple(z in c for z in BASE+(EXTRA,));assert sum(flags_at_site)<=1
            if j in (15,17):v[x,j]=1 if pos(x,j,flags,flags_at_site) else 2;num+=1
            else:
                assert j==16
                tag=''.join('1' if b else '0' for b in flags_at_site);v[x,j]=1 if name((x,j)) in rule[tag] else 2
        for q in combinations(ns,4):assert {v[e] for e in combinations(q,2) if e!=pivot}=={1,2}
    print('Boundary incidences filled',num,'pairs at tP and tR; all 16 classes verified.')

if __name__=='__main__':run()
