"""Retain old links; search by the five *new* vertices' neighborhoods. Every feasible neighborhood extends to a maximal independent one without creating a triangle (the new vertices are mutually blue) or increasing any blue clique."""
from ramsey_path_square_four_port import CAT,T,decode,check,combinations,json
from functools import lru_cache
from collections import Counter

def run():
    prev=json.loads((T/'ramsey_square_exterior_interface.json').read_text());sel=prev['selection'];p=sel['path'];g=decode((CAT/sel['catalogue']).read_text().splitlines()[sel['record']]);V=[r['site'] for r in prev['singles'] if r['options']];ports=[int(n) for n in prev['ports']];mask=lambda v:sum(1<<i for i in v);bits=lambda m:[i for i in range(len(g)) if m>>i&1];P=mask(p);fixed={j:mask([p[c-1] for c in prev['ports'][str(j)]]) for j in ports};forbid={j:mask([i for i in V if g[i]&fixed[j]]) for j in ports}
    @lru_cache(None)
    def alpha(m):
        if not m:return 0
        b=m&-m;i=b.bit_length()-1;return max(alpha(m^b),1+alpha((m^b)&~g[i]))
    @lru_cache(None)
    def rows(m):
        rs=[];q=m
        while True:
            if alpha(q)==q.bit_count() and all(g[i]&q for i in bits(m^q)):rs.append(q)
            if not q:return rs
            q=(q-1)&m
    def solve(S):
        dom={j:rows(S&~forbid[j]) for j in ports};order=sorted(ports,key=lambda j:len(dom[j]));tries=0
        def rec(t,probes,used):
            nonlocal tries
            if t==5:return dict(used)
            j=order[t]
            for q in dom[j]:
                tries+=1;ext=[(m&~(q|fixed[j]),n+1) for m,n in probes];
                if any(alpha(m)+n>=7 for m,n in ext):continue
                w=rec(t+1,probes+ext,used+[(j,q)])
                if w is not None:return w
        # Each pair lists old vertices blue to a subset of ports, and the size of that subset.
        w=rec(0,[(S|P,0)],[]);return w,tries
    def replay(S,w):
        old=bits(S|P);h={i:{k for k in old if g[i]>>k&1} for i in old};
        for j,q in w.items():
            h[j]=set(bits(q|fixed[j]));
            for i in h[j]:h[i].add(j)
        assert not any(check(h,1).values());return {j:bits(w[j]) for j in ports}
    no=[];yes={};counts=Counter();attempts={}
    for k in range(len(V)+1):
        for v in combinations(V,k):
            S=mask(v)
            if any(t&S==t for t in no):continue
            w,t=solve(S)
            if w is None:no.append(S);attempts[S]=t
            else:yes[S]=replay(S,w);counts[k]+=1
    def candidates(bans):return [mask(v) for k in range(len(V)+1) for v in combinations(V,k) if not any(m&mask(v)==m for m in bans)]
    assert set(candidates(no))==set(yes);two=[t for t in no if t.bit_count()==2];assert {tuple(bits(t)) for t in two}=={tuple(r['pair']) for r in prev['pairs'] if r['status']=='joint_only_failure'};pairmax=max(m.bit_count() for m in candidates(two));best=max(counts);ws=[dict(sites=bits(m),extra_red_neighbors=w) for m,w in yes.items() if m.bit_count()==best];upper=[t for t in no];
    # Keep a small checkable certificate: these obstructions alone hit every size-(best+1) choice.
    targets=[mask(v) for v in combinations(V,best+1)]
    for t in reversed(no):
        u=[q for q in upper if q!=t]
        if all(any(q&m==q for q in u) for m in targets):upper=u
    assert all(any(q&m==q for q in upper) for m in targets)
    out=dict(selection=sel,viable=V,counts_by_size=counts,pairwise_upper_bound=pairmax,maximum=best,witnesses=ws,small_upper_cover=[bits(t) for t in upper],minimal_infeasible=[dict(sites=bits(t),row_trials=attempts[t]) for t in no]);(T/'ramsey_square_exterior_capacity.json').write_text(json.dumps(out,indent=1)+'\n');print('pairs bound',pairmax,'feasible',counts,'optima',len(ws),ws[0],'minimal obstruction sizes',Counter(t.bit_count() for t in no),'cover',out['small_upper_cover'])
if __name__=='__main__':run()
