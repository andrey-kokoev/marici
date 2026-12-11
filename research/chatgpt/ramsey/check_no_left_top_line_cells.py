"""Read both top columns at the actual source, with no source-mirror label."""
import json,sys
from pathlib import Path
from itertools import combinations
from collections import defaultdict
from sympy import Poly,QQ,Rational
from check_no_left_top_boundary_lines import pos,boundary,setup,BASE,EXTRA
from check_no_left_pga_top_strip import geom,k,point,join
from check_slant_hinges_free_cut import X
from check_free_cut_extensions import cases

FILE=Path(__file__).with_name('no_left_top_line_cells.json')

def mirror_frame(p,g):
    # The seed is supplied in boundary order. The orientation need not be chosen.
    edges=[[i for i in range(5) if g(h,p[i])==p[i]] for h in (0,2)]
    def ordered(edge):
        a,b=edge;return (a,b) if (a+1)%5==b else (b,a)
    right,top=map(ordered,edges);assert all((a+1)%5==b for a,b in (right,top))
    free,=set(range(5))-set(right)-set(top)
    return [(i,5+j) for i,j in zip(right,top)]+[(5+free,10+free)]

def run(build,geometric=False,reader=None):
    rs,fs=setup();p,g=geom(k);sites=list(p)+[g(h,q) for h in (0,1,2) for q in p];xy=list(map(point,sites));flags=boundary(p,g)
    labs=['k - 1']+[l for l,_ in cases((0,1,2)) if l!='k**2 - 3'];exc={Poly(l,X,domain=QQ).monic():i for i,l in enumerate(labs) if l!='generic'};excluded=Poly(X**2-3,X,domain=QQ)
    src=sorted({x for ns,t in rs for (x,j),v in t.items() if j in (15,17) and not v});lines=list(combinations(range(5),2))+[(i,j) for i,j in combinations((0,1,2,3,4,5,8,9,10,11,14,15,16,17),2) if j>=5 and j<15]; polys={};factors=set(exc)|{excluded}
    if geometric:
        frame=mirror_frame(p,g);(a,b),(c,d),chord=frame;lines=frame+[(a,d),(c,b)]
    for l in lines:
        a,b,c=join(*(xy[i] for i in l));
        for s in src:
            x,y=xy[s];f=a*x+b*y+c;poly=Poly((f.numer*f.denom).as_expr(),X,domain=QQ);polys[l,s]=poly
            if not poly.is_zero:factors.update(z.monic() for z,_ in poly.factor_list()[1])
    ends=sorted((a,b,z) for z in factors for (a,b),_ in z.intervals(eps=Rational(1,10**8)) if 0<a<=b<2);assert all(b<c for (_,b,_),(c,_,_) in zip(ends,ends[1:]));samples=[];last=0
    for a,b,z in ends:
        samples.append((1,(a+last)/2,None));last=b
        if z!=excluded:samples.append((exc.get(z,1),(a+b)/2,z))
    samples.append((1,(last+2)/2,None));groups=defaultdict(lambda:[set(),set()]);cache={}
    for i,v,z in samples:
        _,t=rs[i];tag=tuple(f in fs[i] for f in BASE+(EXTRA,))
        for (s,j),o in t.items():
            if o or j not in (15,17):continue
            key=(s,v,z)
            if key not in cache:
                def sign(f):return 0 if f.is_zero or (z is not None and f.rem(z).is_zero) else (1 if f.eval(v)>0 else -1)
                cache[key]=tuple(sign(polys[l,s]) for l in lines)
            groups[j,tag][bool(pos(s,j,flags,tag))].add(cache[key])
    diff={sum(1<<h for h,(x,y) in enumerate(zip(a,b)) if x!=y) for neg,plus in groups.values() for a in neg for b in plus};assert 0 not in diff
    def valid(ids):
        mask=sum(1<<h for h in ids);return all(d&mask for d in diff)
    if not geometric:
        keep=list(range(len(lines)))
        for h in reversed(range(len(lines))):
            test=[i for i in keep if i!=h]
            if valid(test):keep=test
        for n in range(1,len(keep)):
            best=next((q for q in combinations(range(len(lines)),n) if valid(q)),None)
            if best:keep=list(best);break
    else:
        keep=[0,1,2];assert valid(keep) and not valid((3,4,2))
        assert all(not valid(q) for q in combinations(keep,2))
    print('Shared lines:',[lines[i] for i in keep],flush=True)
    cert={'lines':[list(lines[i]) for i in keep],'positive':{}}
    for j in (15,17):
        for (col,tag),(neg,plus) in groups.items():
            if col!=j:continue
            project=lambda ss:{tuple(x[h] for h in keep) for x in ss};assert not project(neg)&project(plus)
            if reader:
                for val,ss in ((False,neg),(True,plus)):
                    for signs in project(ss):assert reader(j,tag,*signs)==val,(j,tag,signs,val)
            code=str(j)+':'+''.join(str(int(b)) for b in tag);encode=lambda row:''.join('0+-'[i] for i in row)
            cert['positive'][code]=sorted(encode(row) for row in project(plus))
    if build:FILE.write_text(json.dumps(cert,indent=1)+'\n')
    if not reader:assert cert==json.loads(FILE.read_text())
    print('All cut intervals and admitted roots checked.')
    return groups

if __name__=='__main__':run('--build' in sys.argv,'--mirror-frame' in sys.argv)
