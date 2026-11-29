"""A read plan, not a completion solver: plan() sees only the induced path, footprints, and marked port incidences. Truth of the two legal starting graphs is a separately checked precondition. All remaining pair colors are queried nonadaptively."""
from ramsey_path_square_four_port import CAT,T,decode,firstpath,check,combinations,json
from functools import lru_cache
from collections import Counter

def builder(p,F):
    P=set(p);V=sorted(set(range(len(F)))-P);p7,p8=p[6:];ids=lambda t:sum(1<<i for i in t);ep=set(range(22))-P;edges=list(combinations(V,2));E={e:1<<k for k,e in enumerate(edges)};pairs=lambda s:[e for i,e in enumerate(edges) if s>>i&1];templates={}
    # At this stage ALL unknown exterior-exterior pairs are treated as potentially blue.
    for k in range(6):
        for s in combinations(V,k):
            for q in combinations(sorted(P-{p[1],p[3],p7,p8}),5-k):
                path=(p8,)+q
                if any(b in F[a] for a,b in combinations(path,2)) or any(F[a].intersection(path) for a in s):continue
                templates[ids(s)]=(s,sorted(path+s));break
    @lru_cache(None)
    def active(m):return [(s,q) for w,(s,q) in templates.items() if not w&~m]
    def plan(ctx):
        m=dict(ctx);T0=ids(x for x,v in ctx if not v&8);tri=next((x for x,v in ctx if v&8 and p7 in F[x]),None)
        if tri is not None:return [],{},'triangle'
        src={}
        for s,q in active(T0):
            clause=sum(E[x,y] for x,y in combinations(s,2) if not (F[x]&F[y] or m[x]&m[y]));src.setdefault(clause,q)
            if clause==0:return [0],{0:q},'unavoidable seven'
        cs=[]
        for c in sorted(src,key=lambda z:(z.bit_count(),z)):
            if not any(v&c==v for v in cs):cs.append(c)
        return cs,src,'clauses'
    return plan,pairs,E

def run(n,extension=None,selection=None,path_selector=firstpath):
    lines=(CAT/'r37_22.g6').read_text().splitlines()
    while True:
        g=decode(lines[n]);p=path_selector({i:{j for j in range(22) if g[i]>>j&1} for i in range(22)})
        if p:break
        n+=1
    ids=lambda s:sum(1<<i for i in s);P=ids(p);F=[{j for j in p if m>>j&1} for m in g];plan,pairs,E=builder(p,F);V=sorted(set(range(22))-set(p));fixed=[tuple(ids(p[i-1] for i in t) for t in [(1,5,8),(2,5,8),(1,c,8),(2,c,8)]) for c in (4,6)];after=(*fixed[0][:3],ids(p[i-1] for i in (2,4,7)));ct=Counter();hist=Counter();examples={};byk={}
    extra_test=extension(p,F,E) if extension else None
    @lru_cache(None)
    def alpha(m):
        if not m:return 0
        b=m&-m;return max(alpha(m-b),1+alpha((m-b)&~g[b.bit_length()-1]))
    def legal(O,rs):
        ms=[(O,0)]
        for M in rs:
            if any(g[i]&M for i in range(22) if M>>i&1):return False
            plus=[(a&~M,k+1) for a,k in ms];
            if any(alpha(a)+k>=7 for a,k in plus):return False
            ms+=plus
        return True
    def ok(O,ex):return all(legal(O,[a|b for a,b in zip(f,ex)]) for f in fixed)
    dom={x:[m for m in range(16) if ok(P|1<<x,[(1<<x) if m>>i&1 else 0 for i in range(4)])] for x in V};
    def rec(ix,O,ex,ctx):
        k=len(ctx)
        if k>=3 and selection:
            selection(p,F,ctx,lambda j:legal(O,[(a if i!=j else (a & ~(1<<p[7])) | (1<<p[6])) | b for i,(a,b) in enumerate(zip(fixed[0],ex))]))
        elif k>=3:
            cs,src,kind=plan(ctx);union=0
            for c in cs:union|=c
            extra_reject=extra_test(ctx,cs,src,kind,union) if extra_test else False
            queries=pairs(union);red=sum(E[x,y] for x,y in queries if g[x]>>y&1);ans=kind!='triangle' and all(c&red for c in cs);assert ans==legal(O,[a|b for a,b in zip(after,ex)])
            assert (ans if extra_reject=='guaranteed' else (not extra_reject or not ans))
            total=k*(k-1)//2;num=len(queries);ct['cases']+=1;ct['legal']+=ans;ct['all_pairs']+=total;ct['queried']+=num;ct['all_needed_by_rule']+=num==total;ct['zero']+=num==0;hist[num]+=1;z=byk.setdefault(k,Counter());z['contexts']+=1;z['read']+=num;z['all_pairs']+=total
            key=('all' if num==total else 'saved') if num else kind
            if key not in examples or (num and num>examples[key]['nreads']):examples[key]=dict(contacts=ctx,nreads=num,all_pairs=total,clauses=[dict(pairs=pairs(c),six=src[c]) for c in cs],answer=ans,reads=[(x,y,g[x]>>y&1) for x,y in queries])
        for t in range(ix,len(V)):
            x=V[t];o=O|1<<x
            for m in dom[x]:
                ext=tuple(b|(1<<x if m>>j&1 else 0) for j,b in enumerate(ex));
                if ok(o,ext):rec(t+1,o,ext,ctx+[(x,m)])
    rec(0,P,(0,0,0,0),[]);print(n,ct,hist,flush=True);return dict(record=n,path=p,counts=ct,histogram=hist,by_size=byk,examples=examples)
if __name__=='__main__':
    out=[];dest=T/'ramsey_slide_hidden_link_queries.json'
    for n in [1,2]:out.append(run(n));dest.write_text(json.dumps(out,indent=1)+'\n')
