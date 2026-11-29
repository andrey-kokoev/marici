"""Select sites from visible path footprints only. Forcing an old pair color in the old parent is a different test from adding the witness site to the post-slide graph."""
from ramsey_path_square_four_port import CAT,T,decode,check,combinations,json
from itertools import product
from collections import defaultdict,Counter

def run():
    r=json.loads((T/'ramsey_unused_rank_continuation.json').read_text());sel=r['selection'];path=sel['path'];P=set(path);line=(CAT/sel['catalogue']).read_text().splitlines()[sel['record']];g=decode(line);I=set(range(len(g)));F={x:{i for i in P if g[x]>>i&1} for x in I};del g
    opts=defaultdict(list)
    for a in r['contexts']:opts[a['x']].append(a['contacts']);
    pathonly=[set(path[i-1] for i in u) for u in [(1,3,5,8),(1,3,6,8)]];pairs={}
    for x,y in combinations(sorted(opts),2):
        sets=[]
        for s,t in product(opts[x],opts[y]):
            if 25 in s+t or set(s)&set(t) or F[x]&F[y] or not any(not (F[x]|F[y])&u for u in pathonly):continue
            # Red is triangle-safe by the preceding intersections. Blue is the least favorable color for blue sevens. Check both starting arms with that color.
            ok=True
            for cut in [4,6]:
                vs=P|{x,y};h={i:{j for j in vs if (j in F[i] or i in F[j])} for i in vs}
                for j,row in zip(range(22,26),[(1,5,8),(2,5,8),(1,cut,8),(2,cut,8)]):
                    h[j]={path[i-1] for i in row}|({x} if j in s else set())|({y} if j in t else set());
                    for i in h[j]:h[i].add(j)
                if any(check(h,1).values()):ok=False;break
            if ok:sets.append([s,t])
        if not sets:continue
        possible=[]
        for z in sorted(I-P-{x,y}):
            # Red spokes to both ends are compatible with path triangles iff neither endpoint shares a red path neighbor with z. Four blue path sites plus z might force the opposite color.
            a=not F[z]&(F[x]|F[y]);b=any(all(j not in F[i] for i,j in combinations(q,2)) for q in combinations(P-(F[x]|F[y]|F[z]),4));possible.append((int(a)+int(b),z,[a,b]))
        order=sorted(possible,key=lambda t:(-t[0],t[1]));pairs[x,y]=dict(sites=[x,y],contexts=sets,nominee=order[0][1] if order[0][0] else None,priority=order)
    assert sum(len(v['contexts']) for v in pairs.values())==14;(T/'ramsey_omitted_site_commit.json').write_text(json.dumps(list(pairs.values()),indent=1)+'\n')
    source=decode(line);counts=Counter();byctx=Counter()
    for (x,y),row in pairs.items():
        g=source.copy();g[x]&=~(1<<y);g[y]&=~(1<<x);rest=sorted(I-{x,y});w=[(0,[z]) for z in rest if (g[x]&g[y])>>z&1];w += [(1,list(q)) for q in combinations([z for z in rest if not ((g[x]|g[y])>>z)&1],5) if all(not g[i]>>j&1 for i,j in combinations(q,2))];assert len({c for c,q in w})<=1
        def legal(extra,c):
            vs=P|{x,y}|set(extra);h={i:{j for j in vs if g[i]>>j&1} for i in vs}
            if c:h[x].add(y);h[y].add(x)
            return not any(check(h,1).values())
        # For every possible omitted-site budget smaller than the reported minimum, no certificate is contained. The two certificate shapes exhaust all newly forbidden cliques when one link changes.
        if w:
            predicted=w[0][0];cost=min(len(set(q)-P) for c,q in w);ms=[q for c,q in w if len(set(q)-P)==cost];assert cost>0 and legal(ms[0],predicted) and not legal(ms[0],1-predicted);assert legal([],0) and legal([],1)
        else:
            cost=None;ms=[];predicted=None;assert all(legal(rest,c) for c in (0,1))
        z=row['nominee'];hits=bool(z is not None and any(set(q)-P<={z} for c,q in w));actual=source[x]>>y&1;assert predicted is None or predicted==actual;row.update(minimum=cost,certified_color=predicted,old_color=actual,minimum_witnesses=ms,nominee_suffices=hits);counts[str(cost),hits]+=1;byctx[str(cost),hits]+=len(row['contexts']);print(row['sites'],len(row['contexts']),'nominee',z,hits,'cost',cost,'color',actual,'certs',ms[:3])
    out=dict(selection=sel,old_pairs=list(pairs.values()),pair_counts={str(k):v for k,v in counts.items()},context_counts={str(k):v for k,v in byctx.items()});(T/'ramsey_unused_rank_omitted_sites.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
