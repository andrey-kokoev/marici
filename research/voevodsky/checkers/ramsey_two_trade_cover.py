"""Exact minimum set cover on ALL two-row trades only; this lower-bounds the global certificate size. Test that local cover against every three-row trade until a verified rival escapes."""
from ramsey_coverage_alone import D,json,model
from itertools import combinations

def run(c):
    g=c['core'];real=c['coverage']['families'][0]['rows'];rs,ms,_=model(g);pool=set(rs);M=dict(zip(rs,ms));tr=[]
    def violation(rr):
        once=bad=0
        for s in rr:bad|=once&M[s];once|=M[s]
        return bad
    for a,b in combinations(real,2):
        k=a&b;u=a|b;keep=[s for s in real if s not in (a,b)]
        for s in rs:
            t=(u^s)|k
            if s<t and t in pool and s&u==s and s&k==k and s not in real and t not in real:tr.append(violation(keep+[s,t]))
    masks={sum((int(bool(v>>j&1))<<i) for i,v in enumerate(tr)):j for j in range(len(rs))};use=[m for m in masks if m and not any(m!=k and m&k==m for k in masks)];F=(1<<len(tr))-1
    def cover(rem,k):
        if not rem:return []
        if not k:return None
        # Pick least often covered outstanding rival.
        opts=min(([m for m in use if m>>i&1] for i in range(len(tr)) if rem>>i&1),key=len)
        for m in sorted(opts,key=lambda m:-(m&rem).bit_count()):
            w=cover(rem&~m,k-1)
            if w is not None:return [m]+w
    for k in range(1,len(tr)+1):
        w=cover(F,k)
        if w is not None:break
    ds=[masks[m] for m in w];cm=sum(1<<j for j in ds);assert all(v&cm for v in tr);escape=None
    for a,b,c0 in combinations(real,3):
        keep=[s for s in real if s not in (a,b,c0)];u=a|b|c0;three=a&b&c0;two=(a&b)|(a&c0)|(b&c0);t1=u^two;t2=two^three;opts=[s for s in rs if s&u==s and s&three==three and s not in real]
        for s,t in combinations(opts,2):
            if s&t&t1 or t2&~(s|t):continue
            v=three|(t2&~(s&t))|(t1&~(s|t));rr=keep+[s,t,v]
            if v not in pool or v in real or v in (s,t) or violation(rr)&cm:continue
            assert all(sum(r>>i&1 for r in rr)==8-x.bit_count() for i,x in enumerate(g));escape=rr;break
        if escape:break
    return dict(record=c['record'],two_row_rivals=len(tr),minimum_for_two=len(ds),demand_list=[rs[j] for j in ds],three_row_escape=escape)
if __name__=='__main__':
    T=D.parent;out=[run(c) for c in json.loads((T/'ramsey_degree_exact_families.json').read_text()) if c['completes']];print(out);(T/'ramsey_two_trade_cover.json').write_text(json.dumps(out,indent=1)+'\n')
