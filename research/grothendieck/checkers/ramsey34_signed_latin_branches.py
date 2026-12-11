"""Search symmetric reversible Latin completions, with + output red on distinct headers."""
from itertools import combinations, combinations_with_replacement

def solve(n, plus, branch, edge_requests=(), cell_requests=(), on_solution=None):
    # Labels 0,1,2,3,4 = +1,-1,+2,-2,-3. Any fresh branch uses label 5.
    pairs=list(combinations_with_replacement(range(n),2)); idx={p:i for i,p in enumerate(pairs)}
    blocks=[]; by=[[] for _ in pairs]
    for tri in combinations_with_replacement(range(n),3):
        b={}
        for j in range(3):
            k=idx[tuple(tri[:j]+tri[j+1:])]; b[k]=tri[j]
        for k in b:by[k].append(len(blocks))
        blocks.append(b)
    forbidden=[(list(idx[e] for e in combinations(g,2)),color) for size,color in ((3,True),(4,False)) for g in combinations(range(n),size)]
    required=[(idx[tuple(sorted((x,y)))],red) for x,y,red in edge_requests]
    def visit(d):
        if any(k in d and (d[k] in plus)!=red for k,red in required):return None
        if any(all(k in d and (d[k] in plus)==color for k in ks) for ks,color in forbidden):return None
        if len(d)==len(pairs):
            if on_solution is None:return d
            on_solution([[d[idx[tuple(sorted((x,y)))]] for y in range(n)] for x in range(n)])
            return None
        best=None
        for k in range(len(pairs)):
            if k in d:continue
            opts=[blocks[i] for i in by[k] if all(j not in d or d[j]==v for j,v in blocks[i].items())];
            if not opts:return None
            if best is None or len(opts)<len(best):best=opts
        for b in best:
            r=visit(d|b)
            if r is not None:return r
    d={}
    for x,y,z in [(0,0,1),(1,1,2),(0,2,3),(2,2,4),(1,3,branch),*cell_requests]:
        b=blocks[next(i for i in by[idx[x,y]] if blocks[i][idx[x,y]]==z)]
        if any(k in d and d[k]!=v for k,v in b.items()):return None
        d.update(b)
    r=visit(d)
    if r:return [[r[idx[tuple(sorted((x,y)))]] for y in range(n)] for x in range(n)]

if __name__=='__main__':
    for n in range(5,9):
        for b in [1,3,4]+([5] if n>5 else []):
            hit=None
            for k in range(n-4):
                # Non-seed headers indistinguishable except the fresh branch label.
                extras=list(range(6 if b==5 else 5,n));
                if k>len(extras):continue
                s={0,2,*extras[:k]};t=solve(n,s,b)
                if t:hit=(s,t);break
            print(n,b,(hit[0],hit[1][1]) if hit else None,flush=True)
