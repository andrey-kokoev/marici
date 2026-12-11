"""Keep the PGA strip fixed. Split the generic cut wherever a strip sign changes."""
from itertools import combinations
from collections import Counter
from sympy import Poly,Rational,QQ
from pysat.solvers import Solver
from check_no_left_pga_top_strip import point,geom,k
from check_slant_hinges_free_cut import X
from check_free_cut_extensions import cases
from check_no_left_top_signs import data,pivot
from check_no_left_length_toggle import rows

SITES=(5,8,9,10,11)
def feasible(ns,t,sg):
    ids={e:i for i,e in enumerate(t,1)};cs=[]
    for e,v in t.items():
        if not v and e[1]==16 and e[0] in SITES:v=sg[SITES.index(e[0])]
        if v:cs.append([ids[e] if v==1 else -ids[e]])
    for q in combinations(ns,4):
        a=[ids[e] for e in combinations(q,2) if e!=pivot];cs.extend([a,[-x for x in a]])
    with Solver(name='g4',bootstrap_with=cs) as s:return s.solve()

def run():
    p,g=geom(k);fs=[]
    for h,i in ((0,0),(0,3),(0,4),(1,0),(1,1)):
        x,y=point(g(h,p[i]));f=(2*x+y-8)**2-5*(2-k)**2
        fs.append(Poly(f.numer.as_expr(),X));assert not Poly(f.denom.as_expr(),X).count_roots(0,2)
    labels=['k - 1']+[l for l,_ in cases((0,1,2)) if l!='k**2 - 3'];rs=rows();fixed=data();assert len(labels)==len(rs)==16
    exc={Poly(l,X,domain=QQ).monic():i for i,l in enumerate(labels) if l!='generic'};excluded=Poly(X**2-3,X,domain=QQ)
    factors=set(exc)|{excluded}|{z.monic() for f in fs for z,_ in f.set_domain(QQ).factor_list()[1]};roots=[]
    for z in factors:
        for (a,b),_ in z.intervals(eps=Rational(1,10**7)):
            if 0<a<=b<2:roots.append((a,b,z))
    roots.sort();assert all(b<c for (_,b,_),(c,_,_) in zip(roots,roots[1:]));records=set();left=0
    def add(i,val,z=None):
        signs=tuple(0 if z is not None and f.rem(z).is_zero else 1 if f.eval(val)>0 else 2 for f in fs);records.add((i,signs))
    for a,b,z in roots:
        add(1,(left+a)/2)
        if z!=excluded:add(exc.get(z,1),(a+b)/2,z)
        left=b
    add(1,(left+2)/2);counts=Counter()
    for i,sg in sorted(records):
        _,ns,t,_=rs[i];assert fixed[i][0]==ns
        tie=any(not v and (x,16) in t and not t[x,16] for x,v in zip(SITES,sg));a=feasible(ns,t,sg);b=feasible(ns,fixed[i][1],sg);counts[i,tie,a,b]+=1
        print(i,labels[i],''.join('0+-'[v] for v in sg),'tie' if tie else '',a,b)
    assert {i for i,_ in records}==set(range(16))
    _,ns,t,_=rs[0];assert all(not t[x,16] for x in SITES)
    assert not feasible(ns,t,(0,0,2,0,0))
    assert [(a,b) for a in (1,2) for b in (1,2) if feasible(ns,t,(2,2,1,a,b))]==[(1,2)]
    print('Counts:',Counter({key:sum(n for (i,*rest),n in counts.items() if tuple(rest)==key) for key in {k[1:] for k in counts}}))

if __name__=='__main__':run()
