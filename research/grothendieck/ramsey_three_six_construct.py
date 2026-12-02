"""Build a (3,6) join from smaller cyclic sides, without destination data."""
from itertools import combinations


def fill(n,edges,m):
    N=[0]*n
    for i,j in edges:N[i]|=1<<j;N[j]|=1<<i
    if any(N[i]&N[j] for i,j in edges):return
    ind=[0]; facets=[]
    for i,b in enumerate(N):ind += [x|(1<<i) for x in ind if not x&b]
    if any(x.bit_count()>4 for x in ind):return
    F=sorted(x for x in ind if all(x&(b|1<<i) for i,b in enumerate(N)))
    T=[x for x in ind if x.bit_count()+m>5]; misses=[[j for j,t in enumerate(T) if not f&t] for f in F];rem=[5-t.bit_count() for t in T]
    def choose(s,start):
        if len(s)==m:return tuple(s)
        for i in range(start,len(F)):
            if any(rem[j]==0 for j in misses[i]):continue
            for j in misses[i]:rem[j]-=1
            out=choose(s+[F[i]],i)
            if out:return out
            for j in misses[i]:rem[j]+=1
    return choose([],0)


def search():
    # The smaller capacities are 5 and 13. Order by loss, not by a target witness.
    for loss in range(19):
      for n in range(13,max(0,13-loss)-1,-1):
        m=18-loss-n
        if not 1<=m<=5:continue
        for mod in range(n,14):
            for w in (1,2,3):
                for ds in combinations(range(1,mod//2+1),w):
                    for drop in combinations(range(1,mod),mod-n):
                        V=[i for i in range(mod) if i not in drop];E=[(i,j) for i,j in combinations(range(n),2) if min(V[j]-V[i],mod+V[i]-V[j]) in ds]
                        for removed in [()]+[(e,) for e in E]:
                            edges=set(E)-set(removed);out=fill(n,edges,m)
                            if out:
                                arms=[[V[i] for i in range(n) if f>>i&1] for f in out]
                                root=n+m; G=set(edges)|{(a,root) for a in range(n,root)}|{(i,n+a) for a,f in enumerate(out) for i in range(n) if f>>i&1}
                                def free(t):return all(e not in G for e in combinations(t,2))
                                assert not any(all(e in G for e in combinations(t,2)) for t in combinations(range(root+1),3))
                                assert not any(free(t) for t in combinations(range(root+1),6))
                                print('loss',loss,'order',root+1,'modulus',mod,'steps',ds,'drop',drop,'removed',[(V[i],V[j]) for i,j in removed],'arms',arms,flush=True);return
    print('no join in this family')

if __name__=='__main__':search()
