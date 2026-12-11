"""Separate the writer's reservation policy from order-24 necessity. Build
both parents forwards. Fix their links only. Enumerate counts of the four
contact types on the selected edge, mod permutations of the new vertices."""
from itertools import combinations as K,combinations_with_replacement as KR
from collections import Counter
from pysat.solvers import Solver
from check_marked_round_trip import initial_pair,two_arm_step,shared_square,spoke_layer,complementing_turn,entry_row,append_rows,source_step,marks,prepare
from check_pivot_reservation_write import select,rare_marks

def parent(via):
    p,_=two_arm_step(initial_pair());g,C,U=shared_square(p,(0,1));g=spoke_layer(g,C,U) if via==(3,5) else complementing_turn(g,C,U)[0];r,_=entry_row(g,set(range(5)),set(range(8)),via);g=source_step(append_rows(g,[r]),earlier=set(range(8)))
    while list(marks(g)):
        _,r,_=prepare(g);g=append_rows(g,[r])
    return g

def audit(via):
    g=parent(via);c=select(g);p,q=c.p,c.q;n=len(g);V=range(24);new=range(n,24);var={e:i for i,e in enumerate((e for e in K(V,2) if e[1]>=n),1)};cs=[]
    for k,on in [(4,True),(5,False)]:
        for t in K(V,k):
            es=list(K(t,2))
            if all((j in g[i])==on for i,j in es if j<n):cs.append([(-1 if on else 1)*var[e] for e in es if e in var])
    print(via,c,'old common',sorted(g[p]&g[q]),'rare candidates',list(rare_marks(g)),flush=True)
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        for ts in KR(range(4),len(new)):
            a=[var[u,v]*(1 if t&bit else -1) for v,t in zip(new,ts) for u,bit in [(p,2),(q,1)]]
            if not s.solve(assumptions=a):continue
            tests={};common=[v for v,t in zip(new,ts) if t==3];special=[v for v,t in zip(new,ts) if not(t&2)]
            for h,_ in c.covers:tests['can all common miss '+str(h)]=s.solve(assumptions=a+[-var[h,v] for v in common])
            if c.copies:
                from itertools import product
                xs=[v for v,t in zip(new,ts) if not t&1];groups=set();i,j=c.copies
                for bits in product((0,1),repeat=3*len(xs)):
                    if s.solve(assumptions=a+[var[u,v]*(2*b-1) for (u,v),b in zip(((u,v) for v in xs for u in (c.r,i,j)),bits)]):groups.add(tuple(sorted((bits[k+1],bits[k+2]) for k in range(0,len(bits),3) if not bits[k])))
                tests['copy contacts on rows missing both anchors']=sorted(groups)
            print('legal profile (neither,q only,p only,both)',tuple(ts.count(i) for i in range(4)),tests,flush=True)
if __name__=='__main__':
    for via in [(3,5),(4,4)]:audit(via)
