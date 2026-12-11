"""Test one target-dependent turn in addition to the three source readings."""
from itertools import combinations
from collections import defaultdict
from check_no_left_top_line_cells import (setup,geom,k,point,mirror_frame,join,X,Poly,QQ,Rational,cases,boundary,BASE,EXTRA,pos)

def run():
    p,g=geom(k);xy=list(map(point,list(p)+[g(h,q) for h in range(3) for q in p]));rs,fs=setup();flags=boundary(p,g);anchors={i:xy[i] for i in (0,1,2,3,4,5,8,9,10,11,14)};anchors['O']=(xy[1][0],xy[3][1]);src={s for _,t in rs for (s,j),v in t.items() if j in (15,17) and not v};ff=mirror_frame(p,g)
    labs=['k - 1']+[l for l,_ in cases((0,1,2)) if l!='k**2 - 3'];exc={Poly(l,X,domain=QQ).monic():i for i,l in enumerate(labs) if l!='generic'};excluded=Poly(X**2-3,X,domain=QQ);factors=set(exc)|{excluded};pol={}
    def store(key,f):
        q=Poly((f.numer*f.denom).as_expr(),X,domain=QQ);pol[key]=q
        if not q.is_zero:factors.update(z.monic() for z,_ in q.factor_list()[1])
    def add(key,A,B,C):
        a,b,c=join(A,B);store(key,a*C[0]+b*C[1]+c)
    for s in src:
        for l,h in ff:add((s,l,h),xy[l],xy[h],xy[s])
        for j in (15,17):
            store(('turn',s,j,'distance'),sum((x-y)**2 for x,y in zip(xy[s],xy[j]))-4)
            for i,a in anchors.items():add(('turn',s,j,i),xy[s],a,xy[j])
    ends=sorted((a,b,z) for z in factors for (a,b),_ in z.intervals(eps=Rational(1,10**8)) if 0<a<=b<2);assert all(b<c for (_,b,_),(c,_,_) in zip(ends,ends[1:]));samples=[];last=0
    for a,b,z in ends:
        samples.append((1,(a+last)/2,None));last=b
        if z!=excluded:samples.append((exc.get(z,1),(a+b)/2,z))
    samples.append((1,(last+2)/2,None));groups=defaultdict(lambda:[set(),set()]);aa=[*anchors,'distance'];w={}
    for i,val,z in samples:
        def read(q):return 0 if q.is_zero or (z is not None and q.rem(z).is_zero) else 1 if q.eval(val)>0 else -1
        _,t=rs[i];tag=tuple(f in fs[i] for f in BASE+(EXTRA,))
        for (s,j),o in t.items():
            if j not in (15,17) or o:continue
            base=tuple(read(pol[s,l,h]) for l,h in ff);turns=tuple(read(pol['turn',s,j,a]) for a in aa);out=pos(s,j,flags,tag);groups[tag,base][out].add(turns);w.setdefault((tag,base,turns,out),(s,j,i,val,str(z)))
    ds={sum(1<<i for i,(u,v) in enumerate(zip(x,y)) if u!=v) for no,yes in groups.values() for x in no for y in yes};
    assert not all(d&((1<<len(anchors))-1) for d in ds)
    for n in range(len(aa)+1):
        opts=[cs for cs in combinations(range(len(aa)),n) if all(sum(1<<i for i in cs)&d for d in ds)]
        if opts:
            print(n,'turns;',[[aa[i] for i in cs] for cs in opts[:10]]);return
    print('No separating subset')
    for (tag,base),(neg,positive) in groups.items():
        for turns in neg&positive:
            print('Collision:',w[tag,base,turns,False],w[tag,base,turns,True],base,turns);return

def witness():
    from fractions import Fraction as F
    from check_no_left_top_metric_tests import solve
    rs,fs=setup();ns,t=rs[1];readings=[]
    for v,j,sign in ((F(1,10),15,2),(F(6,5),17,1)):
        p,g=geom(v);xy=list(map(point,list(p)+[g(h,q) for h in range(3) for q in p]));x,y=xy[10],xy[j]
        def side(a,b,c):
            u,w,h=join(a,b);d=u*c[0]+w*c[1]+h;return (d>0)-(d<0)
        readings.append(([side(xy[l],xy[h],x) for l,h in mirror_frame(p,g)],[side(x,xy[i],y) for i in ns if i<15]+[side(x,(2,2),y)],sum((a-b)**2 for a,b in zip(x,y))<4))
        assert not t[10,j];t[10,j]=3-sign;assert not solve(rs,fs,subset=(1,));t[10,j]=sign;assert solve(rs,fs,subset=(1,));t[10,j]=0
    assert readings[0]==readings[1];print('Rational witness checked.')

if __name__=='__main__':run();witness()
