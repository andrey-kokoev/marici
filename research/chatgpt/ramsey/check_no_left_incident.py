"""A remote marked length is necessary at the Q/dQ fan. Compare two
rational cuts directly, with no prescribed first sign or default list.
"""
from itertools import combinations
from check_free_cut_extensions import refute
from check_slant_hinges_free_cut import geom,observations,QQ
from check_no_left_length_toggle import rows,first,pivot,name
from check_no_left_short_rule import FILE,choose
import json


def inspect(k):
    hs=(0,1,2);xs,t=observations(k,hs);p,g=geom(k);P,Q,R,S,N=p
    def edge(x,y):return tuple(sorted((xs.index(x),xs.index(y))))
    target=edge(Q,g(1,Q));free=edge(N,g(0,N));assert not t[target] and not t[free]
    # Check the same generating histories through dQ, including aliases.
    names=list('PQRSN')+['gP','gS','gN','dP','dQ'];assert xs[:len(names)]==list(p)+[g(h,z) for h,zz in ((0,(P,S,N)),(1,(P,Q))) for z in zz]
    unit=lambda x,y:sum((a[0]-b[0])**2 for a,b in zip(x,y))==4*k**0
    prefix={(names[i],names[j]):(t[i,j],unit(xs[i],xs[j])) for i,j in combinations(range(len(names)),2)}
    extra=(unit(g(0,S),g(1,P)),unit(g(1,P),g(2,P)),k==1)
    edges=list(combinations(range(len(xs)),2));ids={e:i for i,e in enumerate(edges,1)};cs=[]
    for f in combinations(range(len(xs)),4):
        es=[e for e in combinations(f,2) if e!=free]
        for c in (1,2):
            if not any(t[e]==c for e in es):cs.append(tuple((1 if c==1 else -1)*ids[e] for e in es if not t[e]))
    signs=[c for c in (1,2) if not refute(cs+[((1 if c==1 else -1)*ids[target],)])]
    return prefix,extra,signs


def check():
    a,x,u=inspect(QQ(4,3));b,y,v=inspect(QQ(7,4));e=('gP','dP')
    assert x==y==(False,False,False) and u==[1] and v==[2]
    assert a.keys()==b.keys() and [k for k in a if a[k]!=b[k]]==[e]
    assert a[e]==(0,False) and b[e]==(1,True)
    # Verify the two-distance replacement in the complete earlier fan rule,
    # not just in isolation. Preserve any direct observation of the target.
    rule=json.loads(FILE.read_text());target=(1,11)
    for bit,ns,t,contacts in rows():
        values={}
        for e,o in t.items():
            if o:values[e]=o;continue
            if e==first:values[e]=1 if bit else 2;continue
            if e==target:values[e]=2 if {(5,10),(8,10)}&contacts else 1;continue
            f={('+' if val==1 else '-')+name(z) for z,val in t.items() if val and z[1]<=e[1]}
            values[e]=choose(rule.get(name(e),2),f)
        for q in combinations(ns,4):assert {values[e] for e in combinations(q,2) if e!=pivot}=={1,2}
    print('Remote contact is the sole prefix difference. The two-distance rule works on all legal classes.')

if __name__=='__main__':check()
