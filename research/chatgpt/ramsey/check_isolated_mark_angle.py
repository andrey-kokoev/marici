"""Euclidean plane PGA: scalar and pseudoscalar parts of the direction product.
Exact complex cross-ratio audit. Predictor never queries a third site or edge.
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import combinations
from check_mark_length_completion import V,setup,Solver


def mul(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def conj(z):return z[0],-z[1]
def sub(z,w):return z[0]-w[0],z[1]-w[1]
def ratio(z,w):
    n=mul(z,conj(w));d=sum(x*x for x in w);return tuple(F(x,d) for x in n)


def read(u,v,p,q):
    if p in (u,v) or q in (u,v):return None
    a=mul(sub(q,u),sub(p,v));b=mul(sub(p,u),sub(q,v))
    z=ratio(a,b);return z[0]>0,min(z,ratio(b,a))


def metric_record(u,v,p,q):
    d=lambda a,b:sum(t*t for t in sub(a,b))
    val=read(u,v,p,q)
    # Record which mark end is present rather than assign a finite cross-ratio.
    tag=(p in (u,v),q in (u,v))
    return tag,(None if val is None else val[1]),F(d(u,v),d(p,q))


if __name__=='__main__':
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)}
    obs={e:read(*e,*V[:2]) for e in ids};assert all(val==read(*e[::-1],*V[:2]) for e,val in obs.items())
    clauses=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    tables=defaultdict(dict);counts=Counter()
    for e,val in obs.items():
        if val is None:counts['undefined']+=1;continue
        b,z=val;truth=ids[e] in model;counts[b,truth]+=1;tables[z].setdefault(truth,e)
    print(counts);mixed=[(z,d) for z,d in tables.items() if len(d)==2];print('exact signatures',len(tables),'mixed',len(mixed));print('collision',mixed[:2])
    data=defaultdict(list)
    for e,k in ids.items():
        rec=metric_record(*e,*V[:2]);assert rec==metric_record(*e[::-1],*V[:2])
        data[rec].append((e,k in model))
    for tag in ((False,False),(True,False),(False,True),(True,True)):
        groups=[g for r,g in data.items() if r[0]==tag];bad=[g for g in groups if len({b for _,b in g})>1]
        print(tag,'pairs',sum(map(len,groups)),'records',len(groups),'mixed',len(bad),'example',bad[:1])
