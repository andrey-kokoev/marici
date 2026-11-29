"""Enumerate matched contacts with hereditary pruning. Independent old-blue-six certificate for the post-edit outcome."""
from ramsey_path_square_four_port import CAT,T,decode,check,combinations,json
from functools import lru_cache
from collections import Counter,defaultdict

def run():
    prior=json.loads((T/'ramsey_unused_rank_continuation.json').read_text());sel=prior['selection'];p=sel['path'];g=decode((CAT/sel['catalogue']).read_text().splitlines()[sel['record']]);ps=[22,23,24,25];mask=lambda S:sum(1<<i for i in S);P=mask(p);N=mask(ps);p7,p8=p[6:];dom=defaultdict(list)
    for c in prior['contexts']:dom[c['x']].append(mask(c['contacts']))
    V=sorted(dom);bm=lambda *c:mask(p[i-1] for i in c);fixed=[(bm(1,5,8),bm(2,5,8),bm(1,v,8),bm(2,v,8)) for v in (4,6)];fixedpost=bm(2,4,7)
    @lru_cache(None)
    def alpha(m):
        if not m:return 0
        b=m&-m;return max(alpha(m-b),1+alpha((m-b)&~g[b.bit_length()-1]))
    def legal(O,R):
        # Old and port-only graphs are legal; red triangles were screened on inserting each new site. Check every nonempty blue set of new ports.
        pools=[(O,0)]
        for r in R:
            ext=[(m&~r,n+1) for m,n in pools];
            if any(alpha(m)+n>=7 for m,n in ext):return False
            pools+=ext
        return True
    fs=[mask(t) for t in combinations(range(len(g)),6) if p8 in t and not(mask(t)&fixedpost) and not any(g[i]>>j&1 for i,j in combinations(t,2))];ct=defaultdict(Counter);distinct=defaultdict(set);first={};cases=0
    def dfs(start,O,extra,chosen):
        nonlocal cases
        cases+=1;R=tuple(x|y for x,y in zip(fixed[0],extra));tri=bool(g[p7]&O&(R[3]&~(1<<p8)));miss=next((q for q in fs if not q&~O and not q&extra[3]),0);k=len(chosen);tag=('triangle+' if tri else '')+('blue' if miss else '');tag=tag.strip('+') or 'legal';ct[k][tag]+=1;distinct[k,tag].add(O)
        if tag not in first or (k,chosen)<(len(first[tag]['assignment']),first[tag]['assignment']):first[tag]=dict(assignment=chosen[:],blue_six=[i for i in range(len(g)) if miss>>i&1]);
        for ix in range(start,len(V)):
            x=V[ix];b=1<<x
            for t in dom[x]:
                if any(t>>j&1 and g[x]&z for j,z in zip(ps,extra)):continue
                ex=tuple(z|(b if t>>j&1 else 0) for j,z in zip(ps,extra));o=O|b
                if all(legal(o,[r|z for r,z in zip(f,ex)]) for f in fixed):dfs(ix+1,o,ex,chosen+[(x,t)])
    dfs(0,P,(0,0,0,0),[]);assert ct[1]=={'legal':45,'triangle':4};assert cases==sum(sum(v.values()) for v in ct.values());
    for tag,w in first.items():
        extra={i:[j for j in ps if t>>j&1] for i,t in w.pop('assignment')};old=p+list(extra);w['contacts']=extra
        for v,f in enumerate([*fixed,(*fixed[0][:3],fixedpost)]):
            h={i:{j for j in old if g[i]>>j&1} for i in old};
            for j,r in zip(ps,f):
                h[j]={i for i in p if r>>i&1}|{i for i,a in extra.items() if j in a};
                for i in h[j]:h[i].add(j)
            obs=check(h);assert not any(obs.values()) if v<2 else (bool(obs['red'])==('triangle' in tag) and bool(obs['blue'])==('blue' in tag));
            if v==2:w['post']=obs
    out=dict(selection=sel,old_sixes_avoiding_fixed_contacts=len(fs),counts=ct,cases=cases,unique_retained_sets_per_category={str(key):len(s) for key,s in distinct.items()},first=first);(T/'ramsey_unused_rank_multisite.json').write_text(json.dumps(out,indent=1)+'\n');print(cases,dict(ct),'first',first)
if __name__=='__main__':run()
