"""One-pass common contact writer for the two labeled hosts. The urgency
weight and tie policy are experimental, selected on these inputs. No saved
contact rows, backtracking, SAT call, or candidate output is used by write().
"""
from itertools import combinations
from check_cross_route_return import run, two_arm_step, initial_pair


def obligations(hosts):
    C=set()
    for g in hosts:
        for k,b in [(4,False),(3,False),(3,True)]:
            for q in combinations(range(24),k):
                if not all(g[e]==b for e in combinations(q,2)):continue
                js=((j,) for j in range(5)) if k==4 else (z for z in combinations(range(5),2) if ((z[1]-z[0]) in (1,4))==b)
                for t in js:C.add((tuple(5*i+j for i in q for j in t),b))
    return sorted(C)


def write(C):
    # (vs,b) forbids setting every bit in vs to b.
    cur=list(C);x={};forced=0
    while len(x)<120:
        units={(vs[0],not b) for vs,b in cur if len(vs)==1}
        if units:
            v,val=min(units);forced+=1
        else:
            cost=[[0,0] for _ in range(120)]
            for vs,b in cur:
                for v in vs:cost[v][b]+=10**(6-len(vs))
            v=max((i for i in range(120) if i not in x),key=lambda i:(max(cost[i]),-i));val=cost[v][1]<cost[v][0]
        x[v]=val;rest=[]
        for vs,b in cur:
            if v not in vs:rest.append((vs,b))
            elif val==b:
                w=tuple(i for i in vs if i!=v)
                if not w:raise ValueError('write failed')
                rest.append((w,b))
        cur=rest
    return [tuple(i for i in range(24) if x[5*i+j]) for j in range(5)],forced

if __name__=='__main__':
    p,_=two_arm_step(initial_pair());gs=[run(p,(0,1),v)[1] for v in ((3,5),(4,4))];C=obligations(gs);rows,f=write(C)
    print('obligations',len(C),'forced bits',f,'rows',rows)
    for m in gs:
        for j in range(24,31):
            for i in range(j):m[i,j]=i<24 if j<26 else (i in rows[j-26] if i<24 else i>=26 and (j-i) in (1,4))
        assert all(len({m[e] for e in combinations(q,2)})==2 for q in combinations(range(31),5))
    print('both order-31 writes verified')
