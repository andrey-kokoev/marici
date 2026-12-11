"""External support test. Keep the named old vertices and five fresh ones.
Depth two admits all forbidden-clique constraints using <=2 fresh vertices.
"""
from itertools import combinations
from pysat.solvers import Solver
from check_live_contact_guard import trial


def possible(g,old,depth=2,fresh=5):
    n=len(old); labels=range(n+fresh); pairs=combinations(labels,2)
    ids={p:i+1 for i,p in enumerate(e for e in pairs if e[1]>=n)};last=len(ids)
    cs=[]
    for k,red in ((4,True),(5,False)):
        for count in range(1,min(k,depth)+1):
            for oq in combinations(range(n),k-count):
                if any((old[j] in g[old[i]])!=red for i,j in combinations(oq,2)):continue
                for nq in combinations(range(n,n+fresh),count):
                    cs.append([(-1 if red else 1)*ids[i,j] for i,j in combinations(oq+nq,2) if j>=n])
    for j in range(n,n+fresh-1):
        prev=[]
        for i in range(n):
            a,b=ids[i,j],ids[i,j+1];cs.append(prev+[-a,b]);last+=1
            cs.extend([prev+[a,b,last],prev+[-a,-b,last]]);prev=[-last]
    with Solver(name='cadical195',bootstrap_with=cs) as solver:return solver.solve()

if __name__=='__main__':
    G,_=trial(17);g=[r&set(range(19)) for r in G[:19]]
    for i in (1,3,6,8):g[18]^={i};g[i]^={18}
    vs=list(range(19));print('all:',possible(g,vs),flush=True)
    print('one deletion:')
    for i in vs:print(i,possible(g,[v for v in vs if v!=i]),flush=True)
    print('links 3 and 4; four newcomers full; five newcomers depths 1,2,3,5')
    for c in (False,True):
        for d in (False,True):
            h=[r.copy() for r in g]
            for i,value in ((3,c),(4,d)):
                if (i in h[18])!=value:h[18]^={i};h[i]^={18}
            print(int(c),int(d),possible(h,vs,5,4),[possible(h,vs,k) for k in (1,2,3,5)],flush=True)
