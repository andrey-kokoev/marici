"""Find the smallest site sets that force the sign on Q,dQ at two cuts."""
from itertools import combinations
from check_slant_hinges_free_cut import geom,observations,QQ
from check_free_cut_extensions import refute


def problem(k, ignore_contact=False, keep_free=True):
    xs,t=observations(k,(0,1,2));p,g=geom(k);names={}
    for pre,pts in [('',p)]+[(pre,[g(h,x) for x in p]) for h,pre in enumerate('gdt')]:
        for s,x in zip('PQRSN',pts):names.setdefault(x,pre+s)
    ns=[names[x] for x in xs];target=(ns.index('Q'),ns.index('dQ'));free=(ns.index('N'),ns.index('gN'));ids={e:i for i,e in enumerate(t,1)};groups={}
    if ignore_contact:t[ns.index('gP'),ns.index('dP')]=0
    for q in combinations(range(len(ns)),4):
        edges=[e for e in combinations(q,2) if not keep_free or e!=free];clauses=[]
        for c in (1,2):
            if not any(t[e]==c for e in edges):clauses.append(tuple((1 if c==1 else -1)*ids[e] for e in edges if not t[e]))
        if clauses:groups[q]=clauses
    return ns,target,ids[target],groups


def run(k,wrong):
    ns,e,z,groups=problem(k)
    def forced(s):return refute([(wrong*z,)]+[c for q,cs in groups.items() if all(x in s for x in q) for c in cs])
    sites=set(range(len(ns)));assert len(sites)==14 and forced(sites)
    # Satisfiability survives restriction. Single deletions suffice.
    assert all(not forced(sites-{i}) for i in sites-set(e))
    assert not refute([(-wrong*z,)]+[c for cs in groups.values() for c in cs])
    for label,opts in [('pivot fixed once',{'keep_free':False}),('contact not imposed',{'ignore_contact':True})]:
        _,_,z,groups=problem(k,**opts);print(k,label,'wrong sign excluded:',forced(sites))
    print(k,'all 14 sites necessary')

if __name__=='__main__':
    run(QQ(4,3),-1);run(QQ(7,4),1)
