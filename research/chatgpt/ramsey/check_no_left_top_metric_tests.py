"""Are the tQ scan and the seed-length equality sufficient for the whole top fan?"""
from itertools import combinations
from pathlib import Path
import json,sys
from pysat.solvers import Solver
from check_no_left_pga_five_sites import metric,family
from check_no_left_top_signs import data,pivot,name
from check_no_left_length_toggle import rows

EXTRA=(10,15)
FILE=Path(__file__).with_name('no_left_top_metric_tests.json')
BASE=((5,10),(8,10),(9,10),(3,4,1))

def setup():
    rs=data();features=[]
    for (vals,_),(bit,ns,t,c),(ns2,full) in zip(family((0,1,2),tag=metric),rows(),rs,strict=True):
        assert ns==ns2
        for e,v in vals.items():
            if full.get(e)==0:full[e]=v
        features.append(c)
    return rs,features

def solve(rs,features,extra=(),subset=None,cols=(15,16,17),report=False):
    ids={};cs=[];pairs={}
    def var(k):return ids.setdefault(k,len(ids)+1)
    for i in (range(len(rs)) if subset is None else subset):
        ns,t=rs[i];c=features[i];vs={}
        for e,v in t.items():
            if e==pivot:continue
            key=(e,tuple(z in c for z in BASE+extra if z[1]<=e[1])) if not v and e[1] in cols else (e,i,'private');vs[e]=var(key)
            if v:cs.append([vs[e]*(1 if v==1 else -1)])
            else:pairs[i,e]=vs[e]
        for q in combinations(ns,4):
            a=[vs[e] for e in combinations(q,2) if e!=pivot];cs.extend((a,[-v for v in a]))
    with Solver(name='g4',bootstrap_with=cs) as s:
        if not s.solve():return False
        m=set(s.get_model());assert all(any(x in m for x in c) for c in cs)
        if report:
            rule={}
            for (i,e),v in pairs.items():
                assert e[1] in cols;tag=''.join('1' if z in features[i] else '0' for z in BASE+extra if z[1]<=e[1]);rule.setdefault(tag,{})[name(e)]=1 if v in m else 2
            FILE.write_text(json.dumps({tag:sorted(n for n,v in r.items() if v==1) for tag,r in rule.items()},indent=1)+'\n')
        return True

def run():
    rs,fs=setup()
    for cols in ((15,),(17,),(15,17),(15,16,17)):
        print(cols,solve(rs,fs,cols=cols),'pair obstructions',[z for z in combinations(range(16),2) if not solve(rs,fs,subset=z,cols=cols)],flush=True)
    opts=sorted(set.union(*fs)-set(BASE));print('single additional tests:',[name(z) for z in opts if solve(rs,fs,(z,))],flush=True)

def check(build):
    rs,fs=setup()
    for e,expected in [((9,15),(1,2)),((1,17),(2,1))]:
        for i,v in zip((1,2),expected):
            t=rs[i][1];assert t[e]==0;t[e]=3-v;assert not solve(rs,fs,subset=(i,));t[e]=0
    if build:assert solve(rs,fs,(EXTRA,),report=True)
    r=json.loads(FILE.read_text())
    for (ns,t),c in zip(rs,fs):
        tag=''.join('1' if z in c else '0' for z in BASE+(EXTRA,));assert all(v or e==pivot or e[1]>=15 for e,v in t.items())
        vals={e:v or (1 if name(e) in r[tag] else 2) for e,v in t.items() if e!=pivot}
        for q in combinations(ns,4):assert {vals[e] for e in combinations(q,2) if e!=pivot}=={1,2}
    print('Verified all 16 classes with one extra contact test.')

if __name__=='__main__':
    if '--audit' in sys.argv:run()
    check('--build' in sys.argv)
