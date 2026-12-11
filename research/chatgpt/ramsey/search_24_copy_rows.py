"""Search for an extension by (open/closed, either color) copies of old rows.
Each chosen footprint occurs once. Internal links are free, not copied.
SAT over a selected menu subset; forbid further monochrome fives on demand.
"""
from itertools import combinations as K
from pysat.solvers import Solver
from pysat.card import CardEnc
from check_cross_route_return import initial_pair,two_arm_step,run
from check_diagonal_double_twice import bad_cliques

def trial(via,target,budget=100000):
    p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),via);full=(1<<24)-1
    G=[{i for i in range(24) if i!=j and m[tuple(sorted((i,j)))]} for j in range(24)];old=[[],[]]
    for k in (3,4):
        d=[[],[]];old[k-3]=d
        for q in bad_cliques(G,k):d[int(q[1] in G[q[0]])].append(sum(1<<v for v in q))
    rows={full}
    for i,g in enumerate(G):
        r=sum(1<<v for v in g);rows.update([r,r|1<<i,full^r,full^(r|1<<i)])
    R=[r for r in sorted(rows) if not any(r&q==0 for q in old[1][0])];n=len(R);a=n;cs=[];edge={}
    for i,j in K(range(n),2):
        a+=1;edge[i,j]=a
        for b,common in [(True,R[i]&R[j]),(False,full&~(R[i]|R[j]))]:
            if any(q&common==q for q in old[0][b]):cs.append([-1-i,-1-j,-a if b else a])
    C=CardEnc.atleast(list(range(1,n+1)),target-24,top_id=a);cs.extend(C.clauses)
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        while True:
            left=budget-s.accum_stats()['conflicts'];
            if left<=0:return None
            s.conf_budget(left);z=s.solve_limited();
            if not z:return z
            M=set(s.get_model());take=[i for i in range(n) if i+1 in M][:target-24]
            H=[x.copy() for x in G]+[set() for _ in take]
            for j,i in enumerate(take,24):
                H[j]={v for v in range(24) if R[i]>>v&1};H[j].update(24+k for k,u in enumerate(take[:j-24]) if edge[u,i] in M)
                for v in H[j]:H[v].add(j)
            bad=list(bad_cliques(H,5));
            if not bad:return [sum(1<<i for i in h) for h in H]
            for q in bad:
                b=q[1] in H[q[0]];js=[take[j-24] for j in q if j>=24];assert len(js)>=3
                s.add_clause([-1-i for i in js]+[edge[e]*(-1 if b else 1) for e in K(js,2)])

if __name__=='__main__':
    import sys
    via=(int(sys.argv[1]),int(sys.argv[2]));n=int(sys.argv[3]);print(via,n,trial(via,n,int(sys.argv[4])),flush=True)
