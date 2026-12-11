"""Read the source-target segment at the six endpoints of the three frame joins."""
from itertools import combinations
from collections import defaultdict
from check_no_left_top_line_cells import (setup,geom,k,point,mirror_frame,join,X,Poly,QQ,Rational,cases,boundary,BASE,EXTRA,pos)
from check_no_left_top_boundary_lines import FILE,name,json
from check_no_left_top_signs import data

def run(crossing=False,build=False,compact=False,circle=False):
    rs,fs=setup();raw=data();rule=json.loads(FILE.read_text());p,g=geom(k);flags=boundary(p,g);xy=list(map(point,list(p)+[g(h,q) for h in range(3) for q in p]));frame=mirror_frame(p,g);anchors=sum((list(e) for e in frame),[]);features=[(op,a) for op in ('angle','turn','near','radius','targetRadius') for a in anchors] + [(op,a) for op in ('mid','shift','length','along','half','end','advance','stripMid','stripDelta') for a,_ in frame];labs=['k - 1']+[l for l,_ in cases((0,1,2)) if l!='k**2 - 3'];exc={Poly(l,X,domain=QQ).monic():i for i,l in enumerate(labs) if l!='generic'};skip=Poly(X**2-3,X,domain=QQ);factors=set(exc)|{skip};pol={}
    if crossing:features.append(('cross',frame[1][0]))
    if circle:
        from check_no_left_segment_tree import FILE as TREE
        features=list(map(tuple,json.loads(TREE.read_text())['features']))+[(op,10) for op in (('polar','meet','secant') if circle=='all_circle' else (circle,))]
    for s,j in {e for _,t in raw for e,v in t.items() if not v and e[1]>=15}:
        for op,a in features:
            u,v=[tuple(x-y for x,y in zip(xy[b],xy[a])) for b in (s,j)]
            f=sum(x*y for x,y in zip(u,v)) if op=='angle' else u[0]*v[1]-u[1]*v[0] if op=='turn' else sum(x*x-y*y for x,y in zip(u,v))
            if op in ('mid','shift'):
                b=dict(frame)[a];l,h,c=join(xy[a],xy[b]);f=l*(u[0]+v[0])+h*(u[1]+v[1]) if op=='mid' else l*(u[0]-v[0])+h*(u[1]-v[1])
            if op in ('stripMid','stripDelta'):
                l,h,_=join(xy[a],xy[dict(frame)[a]]);offset=l*(u[0]+v[0])+h*(u[1]+v[1]) if op=='stripMid' else l*(u[0]-v[0])+h*(u[1]-v[1]);f=offset**2-(2 if op=='stripMid' else 1)**2*(l*l+h*h)**2
            if op in ('radius','targetRadius'):f=sum((x-y)**2 for x,y in zip(u,v))-sum(x*x for x in (u if op=='radius' else v))
            if op in ('along','half','end','advance'):
                delta=[x-y for x,y in zip(xy[dict(frame)[a]],xy[a])];f=sum(d*(x-y if op=='advance' else x+y) for d,x,y in zip(delta,u,v))-{'along':0,'advance':0,'half':1,'end':2}[op]*sum(d*d for d in delta)
            if op=='cross':
                l,h,_=join(xy[a],xy[dict(frame)[a]]);width=l*l+h*h;f=(l*u[0]+h*u[1]-width)*(l*v[0]+h*v[1]-width)
            if op=='polar':f=sum(i*j0 for i,j0 in zip(u,v))-sum((x-y)**2 for x,y in zip(xy[0],xy[1]))
            if op=='meet':
                l,h,c=join(xy[2],xy[9]);w=l*l+h*h;A,B=(l*x+h*y+c-w for x,y in (xy[s],xy[j]));f=sum((B*i-A*j0)**2 for i,j0 in zip(u,v))-sum((x-y)**2 for x,y in zip(xy[0],xy[1]))*(B-A)**2
            if op=='secant':
                # Squared distance from d(P) to the supporting line, less the marked radius squared, times |XT|^2.
                f=(u[0]*v[1]-u[1]*v[0])**2-sum((x-y)**2 for x,y in zip(xy[0],xy[1]))*sum((x-y)**2 for x,y in zip(u,v))
            if op=='length':
                b=dict(frame)[a];f=sum((x-y)**2 for x,y in zip(u,v))-sum((x-y)**2 for x,y in zip(xy[a],xy[b]))
            z=Poly((f.numer*f.denom).as_expr(),X,domain=QQ);pol[s,j,op,a]=z
            if not z.is_zero:factors.update(h.monic() for h,_ in z.factor_list()[1])
    ends=sorted((a,b,z) for z in factors for (a,b),_ in z.intervals(eps=Rational(1,10**9)) if 0<a<=b<2);assert all(b<c for (_,b,_),(c,_,_) in zip(ends,ends[1:]));samples=[];last=0
    for a,b,z in ends:
        samples.append((1,(last+a)/2,None));last=b
        if z!=skip:samples.append((exc.get(z,1),(a+b)/2,z))
    samples.append((1,(last+2)/2,None));groups=defaultdict(lambda:[set(),set()]);witness={};
    probes=[Rational(29,16),Rational(13,8),Rational(31,19),Rational(9,5),Rational(18,11)];samples=[(1,q,None) for q in probes if all(z.eval(q) for z in factors)]+samples
    for i,v,z in samples:
        tag=tuple(f in fs[i] for f in BASE+(EXTRA,));code=''.join(str(int(b)) for b in tag);cache={}
        def sign(q):
            if q not in cache:cache[q]=0 if q.is_zero or (z is not None and q.rem(z).is_zero) else 1 if q.eval(v)>0 else -1
            return cache[q]
        for (s,j),o in raw[i][1].items():
            if j<15 or o:continue
            ans=pos(s,j,flags,tag) if j!=16 else rs[i][1][s,j]==1 if rs[i][1][s,j] else name((s,j)) in rule[code];key=tuple(sign(pol[s,j,op,a]) for op,a in features);groups[tag][bool(ans)].add(key);witness.setdefault((tag,key,bool(ans)),(i,str(v),str(z),name((s,j))))
    if circle:
        from check_no_left_crossing_exceptions import audit
        rows=sorted({(key+tuple(map(int,tag)),v) for tag,gs in groups.items() for v,keys in enumerate(gs) for key in keys});audit(rows,[list(f) for f in features]+[['cut',s] for s in ('P','S','N','mid','extra')],build,'circle' if circle=='secant' else circle);return
    masks={sum(1<<i for i,(x,y) in enumerate(zip(p,n)) if x!=y) for neg,positive in groups.values() for n in neg for p in positive};
    if 0 in masks:
        if crossing:
            for tag,(neg,positive) in groups.items():
                for key in sorted(neg&positive):print('Crossing collision',witness[tag,key,False],witness[tag,key,True]);return
        from check_no_left_top_metric_tests import solve
        tag=(False,)*5;neg,positive=groups[tag];pair=next(key for key in neg&positive if witness[tag,key,False]==(1,'29/16','None','dN/tR') and witness[tag,key,True]==(1,'29/16','None','dN/tQ'))
        t=rs[1][1];assert not t[14,16] and not t[14,17];allowed=[]
        for a,b in ((1,1),(1,2),(2,1),(2,2)):
            t[14,16],t[14,17]=a,b
            if solve(rs,fs,subset=(1,)):allowed.append((a,b))
        t[14,16]=t[14,17]=0;assert allowed==[(1,2)];print(len(pair),'identical readings at 29/16; only dN/tQ positive, dN/tR negative permits a completion.');return
    if compact:
        from check_no_left_segment_list import certify
    else:
        from check_no_left_segment_tree import certify
    if compact:certify(groups,features,masks,build,witness)
    else:certify(groups,features,masks,build)

if __name__=='__main__':
    import sys
    run('--cross' in sys.argv,'--build' in sys.argv,'--compact' in sys.argv,'secant' if '--circle' in sys.argv else 'meet' if '--meet' in sys.argv else 'polar' if '--polar' in sys.argv else 'all_circle' if '--all-circle' in sys.argv else False)
