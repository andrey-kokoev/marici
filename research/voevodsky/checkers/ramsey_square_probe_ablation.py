"""All four-port assignments via products of maximal triangle-safe exterior rows. A restricted independent row always extends to a globally maximal one on the allowed exterior. Feasible retained subsets are scored by a subset-AND transform of blue-clique clauses."""
from ramsey_path_square_four_port import CAT,T,decode,check,combinations,json
from itertools import product
from collections import Counter

def run():
    sel=json.loads((T/'ramsey_path_square_selection.json').read_text());p=sel['path'];g=decode((CAT/sel['catalogue']).read_text().splitlines()[sel['record']]);V=sorted(set(range(len(g)))-set(p));N=1<<len(V);PM=sum(1<<i for i in p);ids=lambda m:[v for i,v in enumerate(V) if m>>i&1];ext=lambda s:sum(1<<i for i,v in enumerate(V) if v in s);bm=lambda s:sum(1<<i for i in s);raw=[bm(ids(m)) for m in range(N)];blue={i:[] for i in range(2,7)}
    def old(q,pool,n):
        if n>=2:blue[n].append((q,ext([i for i in V if q>>i&1])))
        if n==6:return
        while pool:
            b=pool&-pool;pool-=b;old(q|b,pool&~g[b.bit_length()-1],n+1)
    old(0,(1<<len(g))-1,0);prior=json.loads((T/'ramsey_square_exterior_capacity.json').read_text());target=[[5,10,13],[6,15,21]];out={};feas={}
    for cut,probe in [(4,True),(4,False),(6,False)]:
        rr=sorted([(1,5,8),(2,5,8),(1,cut,8),(2,cut,8)])+([(3,)] if probe else []);fixed=[bm(p[c-1] for c in r) for r in rr];nr=len(rr);dom=[]
        for fixedrow in fixed:
            vs=[v for v in V if not g[v]&fixedrow];dom.append([fixedrow|bm(s) for k in range(len(vs)+1) for s in combinations(vs,k) if not any(g[x]>>y&1 for x,y in combinations(s,2)) and all(g[v]&bm(s) for v in set(vs)-set(s))]);
        ass=list(product(*(range(len(d)) for d in dom)));M=(1<<len(ass))-1;by=[[0]*len(d) for d in dom]
        for h,row in enumerate(ass):
            for j,v in enumerate(row):by[j][v]|=1<<h
        ok=[M]*N
        for k in range(7-nr,7):
            need=7-k
            for q,e in blue[k]:
                # Bits identify assignments missing q at this particular port.
                miss=[sum(by[j][i] for i,m in enumerate(d) if not m&q) for j,d in enumerate(dom)];avail=[m for m in miss if m];
                for js in combinations(avail,need):
                    bad=M
                    for h in js:bad&=h
                    ok[e]&=~bad
        for i in range(len(V)):
            for m in range(N):
                if m>>i&1:ok[m]&=ok[m^(1<<i)]
        name=f'{cut}/'+('probe' if probe else 'bare');feas[name]=set(m for m in range(N) if ok[m]);hist=Counter(m.bit_count() for m in feas[name]);best=max(hist)
        def witness(m):
            if not ok[m]:return None
            old=ids(m)+p;h={i:{j for j in old if g[i]>>j&1} for i in old};a=ass[(ok[m]&-ok[m]).bit_length()-1];extra={}
            for j,c in enumerate(a):
                n=22+j;r=dom[j][c];h[n]={i for i in old if r>>i&1};extra[n]=sorted(h[n]-set(p));
                for i in h[n]:h[i].add(n)
            assert not any(check(h,1).values());return dict(sites=ids(m),extra=extra)
        tests=[witness(ext(s)) for s in target];blocked=[s['sites'] for s in prior['minimal_infeasible'] if not ok[ext(s['sites'])]];out[name]=dict(ports=rr,counts=hist,best=best,order=8+nr+best,triples=tests,remaining_prior_blocks=blocked,example=witness(next(m for m in range(N) if ok[m] and m.bit_count()==best)),assignments=len(ass));print(name,hist,best,blocked,tests,flush=True)
        if probe:
            V0=set(prior['viable']);bs=[ext(s['sites']) for s in prior['minimal_infeasible']];assert feas[name]=={m for m in range(N) if not m&~ext(V0) and not any(m&b==b for b in bs)}
    a,b,c=[feas[k] for k in ['4/probe','4/bare','6/bare']];assert a<=b;out['contrast']=dict(recovered=len(b-a),bare_both=len(b&c),bare_left_only=len(b-c),bare_right_only=len(c-b));print(out['contrast']);(T/'ramsey_square_probe_ablation.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
