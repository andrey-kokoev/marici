"""One strip test for both seed-to-slant pairs at the ends of the marked arms."""
from itertools import combinations
from pathlib import Path
import sys,json
from sympy import Poly
from check_slant_hinges_free_cut import geom,k,X
from check_no_left_length_toggle import rows,fit,name,first,pivot
from check_hinge_pivots import family

FILE=Path(__file__).with_name('no_left_marked_arms.json')

def vector(y,x):return tuple(a[0]-b[0] for a,b in zip(x,y))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def positive(f):
    # Each tested projection has constant sign throughout the open cut interval.
    if not f:return False
    p=Poly(f.numer.as_expr(),X);assert f.denom==1
    for end in (0,2):
        while p.eval(end)==0:p=p.exquo(Poly(X-end,X))
    assert not p.count_roots(0,2)
    return f.numer.as_expr().subs(X,1)>0

def strips():
    p,g=geom(k);out={}
    for j in (1,4):
        arm=vector(p[0],p[j]);sq=dot(arm,arm);normal=vector(p[0],g(0,p[0]));along_normal=dot(arm,normal)!=0
        eligible=[0]
        for i in range(1,5):
            s=dot(arm,vector(p[0],p[i]))
            if positive(s) and positive(sq-s):eligible.append(i)
        out[j]=along_normal,eligible
    return out

def arm_rows():
    strips_by_arm=strips()
    def metric(p,g):
        sq=lambda x,y:dot(vector(x,y),vector(x,y));unit=sq(p[0],p[1]);vals={}
        for j,(base,eligible) in strips_by_arm.items():
            assert [i for i in range(5) if sq(p[i],p[j])==unit]==[0]
            hit=any(sq(g(1,p[0]),g(0,p[i]))==unit for i in eligible)
            vals[j,10+j]=1 if base!=hit else 2
        return vals
    rs=rows();assert len(rs)==16
    for (vals,(r,n,_)),(_,ns,t,_) in zip(family((0,1,2),tag=metric),rs,strict=True):
        assert n==len(ns) and tuple(t.values())==r
        for e,v in vals.items():t[e]=t[e] or v
    return rs

def verify(rs,file,build):
    if build:file.write_text(json.dumps(fit(rs),indent=1)+'\n')
    rule=json.loads(file.read_text());pos=set(rule['positive']);ts=rule['toggles']
    for bit,ns,t,cs in rs:
        vals={}
        for e,o in t.items():
            fs={name(f) for f in cs if f[1]<=e[1]};s=bit if e==first else (name(e) in pos)^(len(fs.intersection(ts.get(name(e),[])))%2)
            vals[e]=o or (1 if s else 2)
        assert not t[pivot]
        for q in combinations(ns,4):assert {vals[e] for e in combinations(q,2) if e!=pivot}=={1,2}

if __name__=='__main__':
    verify(arm_rows(),FILE,'--build' in sys.argv)
    print('Both marked arms checked on all 16 classes:',strips())
