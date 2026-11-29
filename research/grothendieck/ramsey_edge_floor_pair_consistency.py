"""Same local consistency rule on all (3,5) cores. Four slots have prescribed
sizes. Retain a pair only if each third slot has a compatible witness. No
simultaneous fourth witness, optimization or core-specific weights are used."""
from itertools import combinations_with_replacement as cr,combinations
from ramsey_edge_floor_relax import problem,levels,parents

def survivors(g):
 I,R,A,b=problem(g);by={d:[i for i,r in enumerate(R) if r.bit_count()==d] for d in (3,4)};bad={c:[sum(1<<j for j,s in enumerate(I) if not r&s and b[j]==c) for r in R] for c in (1,2)};saved=[]
 for ds in cr([3,4],4):
    if sum(ds)>b[-1]:continue
    D=[by[d] for d in ds];E={(i,j):{(a,t) for a in D[i] for t in D[j] if not bad[1][a]&bad[1][t]} for i,j in combinations(range(4),2)}
    def ok(i,j,a,t):return (a,t) in E[i,j] if i<j else (t,a) in E[j,i]
    while all(E.values()):
        drop=[]
        for (i,j),pairs in E.items():
            for a,t in pairs:
                if any(not any(ok(i,k,a,v) and ok(j,k,t,v) and not (bad[2][a]&bad[2][t]&bad[2][v]) for v in D[k]) for k in range(4) if k not in (i,j)):drop.append((i,j,a,t))
        if not drop:saved.append(ds);break
        for i,j,a,t in drop:E[i,j].remove((a,t))
 return saved
if __name__=='__main__':
 for i,g in enumerate(parents(12,levels())):print(i,sum(v.bit_count() for v in g)//2,survivors(g),flush=True)
