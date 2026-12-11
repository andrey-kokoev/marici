"""Freeze the read of the old columns after each forced-link layer. Check
how early the required first-row promises follow with at most six misses.
No SAT and no assignment of either color to an undecided old link."""
from itertools import combinations as K
from check_spoke_role_writer import F,V,v,old,pins

def known(q,b,P):return all(P.get(e)==b for e in K(sorted(q),2))
def old_layers():
    P=pins.copy();lits=set();yield P.copy()
    while True:
        live=[set(c)-{-i for i in lits} for c in old if not lits.intersection(c)];assert all(live);step={next(iter(c)) for c in live if len(c)==1}-lits
        if not step:break
        lits|=step;P.update({e:i in lits for e,i in v.items() if i in lits or -i in lits});yield P.copy()
def records(P):
    triangles=[set(t) for t in K(sorted(F),3) if known(t,True,P)];four=[[set(t) for t in K(sorted(V),4) if known(t,b,P)] for b in (True,False)]
    def covers(D):
        if len(D)>6:return set()
        t=next((t for t in triangles if not D&t),None)
        if t is None:return {frozenset(D|set(extra)) for k in range(7-len(D)) for extra in K(sorted(F-D),k)}
        return set.union(*(covers(D|{i}) for i in t))
    L=[]
    for d in covers(set()):
        H=F-d;M=set(d)
        while True:
            n=len(H)+len(M)
            for a,b,qs in ((H,M,four[0]),(M,H,four[1])):
                for q in qs:
                    if len(q-a)==1:b.update(q-a)
            if H&M or any(q<=H for q in four[0]) or any(q<=M for q in four[1]):break
            if len(H)+len(M)==n:L.append((d,H,M));break
    return L
if __name__=='__main__':
    for k,P in enumerate(old_layers()):
        L=records(P);core=set.intersection(*(h for _,h,_ in L));print('layer',k,'old links added',len(P)-len(pins),'masks',len(L),'core',sorted(core),flush=True)
        if {9,18,21,23}<=core:break
    tri=[set(t) for t in K(sorted(F),3) if known(t,True,P)];fours=[set(t) for t in K(sorted(F),4) if known(t,False,P)];base=[set(d) for k in range(7) for d in K(sorted(F),k) if all(set(d)&t for t in tri) and not any(t<=set(d) for t in fours)];assert len(base)==12
    bad=[d for d in base if {14,21,22}<=d];assert len(bad)==5
    for d in bad:
        h=F-d;assert {2,3,5,6}<=h and ({4,15}<=h or {7,23}<=h)
    assert all(known(q,False,P) for q in [(14,20,21,22),(11,16,18,24),(24,25,26,27)])
    assert all(known(q,True,P) for q in [(2,3,20,i) for i in (24,26,27)]+[(2,3,18,25),(5,6,16,25),(4,11,15,25),(7,11,23,25)])
    good=[d for d in base if d not in bad];assert set(map(frozenset,good))=={d for d,h,m in L};print('seven masks: common omissions',sorted(set.intersection(*good)),'common footprint contacts',sorted(F-set.union(*good)))
    assert all(known((4,7,i,22),False,P) for i in (9,18,19));assert all(known((0,1,18,i),True,P) for i in (25,26,27))
