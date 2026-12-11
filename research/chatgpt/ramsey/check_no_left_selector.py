"""Five necessary lists for the legal cuts with the left mirror absent.
Use --build to extract the ten incompatibility cores. Verification does not
use SAT. The impossible cut is handled by check_exceptional_cut_proof.py.
"""
import json,sys
from itertools import combinations
from pathlib import Path
from check_no_top_selector import shrink
from check_three_hinge_defaults import FILE,encode,obligations,family,refute

HS=(0,1,2)
CORE=Path(__file__).with_name('no_left_incompatibility.json')


def tag(p,g):
    P,Q,R,S,N=p;r=lambda x:g(0,x);d=lambda x:g(1,x);t=lambda x:g(2,x)
    def sq(x,y):return sum((a[0]-b[0])**2 for a,b in zip(x,y))
    def unit(x,y):return sq(x,y)==sq(P,Q)
    if sq(Q,R)==sq(R,((Q[0]),N[1])):i=2  # R bisects the right side
    elif d(P)==t(Q):i=3
    elif unit(r(P),d(P)) or unit(r(S),d(Q)):i=4
    elif unit(r(S),d(P)) or unit(r(N),d(P)):i=0
    else:i=1
    k=2-R[1][0];one=k**0;z=P[0][0]
    eqs=(k-one,2*k-one,3*k-4*one,4*k-7*one,k*k-16*k+9*one)
    return i,tuple(n for n,e in enumerate(eqs) if e==z)


def check(building):
    lists=list(map(set,json.loads(FILE.read_text())['012']['positive']));special={}
    assert len(lists)==5
    for (i,labels),row in family(HS,tag=tag):
        cs=obligations(HS,[row]); pos=lists[i]
        assert all(any((s in pos)==(c==1) for s in ss) for c,ss in cs)
        for label in labels:special[label]=cs
    assert set(special)==set(range(5))
    cores={} if building else json.loads(CORE.read_text())
    for a,b in combinations(range(5),2):
        key=f'{a}{b}'; union=special[a]|special[b]
        if building:cores[key]=shrink(union)
        core={(c,tuple(ss)) for c,ss in cores[key]};assert core<=union
        _,(cl,)=encode([core]);assert refute(cl)
    if building:CORE.write_text(json.dumps(cores,indent=1)+'\n')
    print('Five lists cover the legal cuts. All ten incompatibilities verified.')

if __name__=='__main__':check('--build' in sys.argv)
