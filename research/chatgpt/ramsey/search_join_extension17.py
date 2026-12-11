"""Look ahead to 17 sites. No adjacency table is input. Requires python-sat."""
from itertools import combinations
from check_backward_join_insertion import candidates, cross, on, lines, Solver

seed=((-1,0,1),(1,0,1),(1,1,1),(0,2,1),(-1,2,1))
pairs=list(combinations(range(17),2))
idx={p:i+1 for i,p in enumerate(pairs)}
rows=[[idx[p] for p in combinations(four,2)] for four in combinations(range(17),4)]
clauses=[c for row in rows for c in (row,[-i for i in row])]
clauses += [[idx[i,j] if j-i in (1,4) else -idx[i,j]] for i,j in combinations(range(5),2)]

def fit(v):
    extra=[]; first={}
    for i,j in combinations(range(len(v)),2):
        l=cross(v[i],v[j]); k=idx[i,j]
        h=first.setdefault(l,k)
        if k!=h:extra.extend(([-h,k],[h,-k]))
    # Unplaced vertices can be ordered by their color to vertex 0.
    for j in range(len(v),16):extra.append([-idx[0,j+1],idx[0,j]])
    with Solver(name='cadical195',bootstrap_with=clauses+extra) as s:
        if s.solve():return set(s.get_model())

def verify(v,model):
    red={cross(v[i],v[j]) for (i,j),k in idx.items() if k in model}
    for (i,j),k in idx.items():assert (cross(v[i],v[j]) in red)==(k in model)
    assert all(sum(on(l,p) for p in v)<=3 for l in lines(v))
    assert all(0<sum(cross(a,b) in red for a,b in combinations(f,2))<6 for f in combinations(v,4))
    assert all((cross(v[i],v[j]) in red)==(j-i in (1,4)) for i,j in combinations(range(5),2))
    return red

# A plain meet only imposes equalities on joins through the new point.
# Try permuting an unused site of a satisfying model into that position.
def extend(v,unused,adj):
    if not unused:return v,adj
    byline={cross(v[i],v[j]): adj[i][j] for i,j in combinations(range(len(v)),2)}
    for p in candidates(v):
        need=[(i,byline[l]) for i,a in enumerate(v) if (l:=cross(p,a)) in byline]
        for j in range(len(v),17):
            if all(adj[i][j]==b for i,b in need):
                perm=list(range(17)); k=len(v); perm[k],perm[j]=j,k
                new=[[adj[a][b] for b in perm] for a in perm]
                ans=extend(v+(p,),unused-1,new)
                if ans:return ans

def compare(pts,red):
    # Post-check only. QuarterTurn17Readout.agda checks the residue test and
    # the mark 16 -> 1 against the executable reference output.
    squares={i*i%17 for i in range(1,17)}
    def find(m):
        if len(m)==17:return m
        opts={i:[k for k in range(17) if k not in m.values() and all(
            (cross(pts[i],pts[j]) in red)==((k-h)%17 in squares) for j,h in m.items())]
            for i in range(17) if i not in m}
        i=min(opts,key=lambda a:len(opts[a]))
        for k in opts[i]:
            hit=find({**m,i:k})
            if hit:return hit
    match=find({0:16,1:1}); assert match is not None
    assert len(set(match.values()))==17 and all((cross(pts[i],pts[j]) in red)==
        ((match[i]-match[j])%17 in squares) for i,j in pairs)
    return [match[i] for i in range(17)]

if __name__=='__main__':
    v=seed
    while len(v)<12:v+= (candidates(v)[0],)
    for n in range(len(v),4,-1):
        print('prefix',n,flush=True); m=fit(v[:n]);
        if not m:continue
        adj=[[idx.get(tuple(sorted((i,j)))) in m for j in range(17)] for i in range(17)]
        ans=extend(v[:n],17-n,adj)
        if ans:
            pts,adj=ans; m={k for (i,j),k in idx.items() if adj[i][j]}; red=verify(pts,m)
            print('points',pts,'selected supports',sorted(red),flush=True)
            print('post-check marked map',compare(pts,red));break
