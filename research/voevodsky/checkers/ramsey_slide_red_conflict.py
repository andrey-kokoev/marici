"""Check whether the read plan demands an impossible red graph. No hidden pair color is passed to the predictor. The last tier also incorporates local starting-graph constraints."""
from ramsey_slide_hidden_link_queries import run as score,T,json,Counter,combinations,lru_cache
from ramsey_retention_slice import has

def analyze(n,acceptance=False,minimum=False):
    ct=Counter();examples={}
    def build(p,F,E):
        edges={b:e for e,b in E.items()};P=set(p);ports=list(range(22,26));ids=lambda x:sum(1<<i for i in x);I=ids(p+ports);graphs=[]
        for c,end in [(4,8),(6,8),(4,7)]:
            h=[0]*26
            for i in p:h[i]=ids(F[i])
            for j,cols in zip(ports,[(1,5,8),(2,5,8),(1,c,8),(2,c,end)]):
                h[j]=ids(p[i-1] for i in cols)
                for i in cols:h[p[i-1]]|=1<<j
            graphs.append(h)
        @lru_cache(None)
        def best(arm,m):
            if not m:return 0
            b=m&-m;i=b.bit_length()-1;r=best(arm,m-b);s=b|best(arm,(m-b)&~graphs[arm][i]);return s if s.bit_count()>r.bit_count() else r
        def view(m):return [e for v,e in edges.items() if m&v]
        @lru_cache(None)
        def required(group):
            avail=I
            for i,m in group:avail&=~(ids(F[i])|(m<<22))
            need=7-len(group)
            for arm in (0,1):
                old=best(arm,avail)
                if old.bit_count()>=need:
                    q=[i for i in range(26) if old>>i&1][:need];cl=sum(E[x,y] for (x,a),(y,b) in combinations(group,2) if not(a&b or F[x]&F[y]));return cl,(arm,q+[x for x,m in group])
            return None
        def solve(cs,tris):
            cs=sorted(set(cs),key=lambda x:(x.bit_count(),x));minimal=[]
            for c in cs:
                if not any(k&c==k for k in minimal):minimal.append(c)
            def find(red):
                if any(t&red==t for t in tris):return None
                for c in minimal:
                    if not c&red:
                        while c:
                            b=c&-c;c-=b;sol=find(red|b)
                            if sol is not None:return sol
                        return None
                return red
            return find(0)
        def replay(ctx,red,post=True):
            for arm,h0 in enumerate(graphs):
                h=h0[:];V=I|ids(x for x,m in ctx)
                for i,m in ctx:
                    h[i]=ids(F[i])|m<<22
                    for j in p+ports:
                        if h[i]>>j&1:h[j]|=1<<i
                for x,y in view(red):h[x]|=1<<y;h[y]|=1<<x
                assert not has(h,V,3) and bool(has([~z for z in h],V,7))==(arm==2 and not post)
        def test(ctx,cs,src,kind,union):
            if not union:return False
            ct['with_reads']+=1;vs=[x for x,_ in ctx];tris=[E[x,y]|E[x,z]|E[y,z] for x,y,z in combinations(vs,3)];units=sum(c for c in cs if c.bit_count()==1);ss={c:('slide',q+[25]) for c,q in src.items() if c in cs}
            if any(t&units==t for t in tris):tag='forced_triangle'
            elif solve(cs,tris) is None:tag='slide_hit_conflict'
            else:
                starts={}
                for k in range(2,min(len(ctx),7)+1):
                    for W in combinations(ctx,k):
                        rec=required(W)
                        if rec:
                            c,(arm,q)=rec;starts.setdefault(c,('start_'+str(arm),q));ss.setdefault(c,starts[c])
                w=solve(ss,tris)
                if w is not None:
                    replay(ctx,w);ct['admits_success']+=1
                    if not acceptance:return False
                    direct=all(any(not a&~c for a in starts) for c in cs)
                    for c in cs:
                        if any(not a&~c for a in starts):continue
                        f=solve([a&~c for a in starts],tris)
                        if f is None:continue
                        assert not f&c;replay(ctx,f,False);ct['ambiguous']+=1;ct['ambiguous_plan_reads']+=union.bit_count()
                        if 'ambiguous' not in examples or (f^w).bit_count()<examples['ambiguous']['changed_links']:
                            examples['ambiguous']=dict(contacts=ctx,success_red=view(w),failure_red=view(f),changed_links=(f^w).bit_count(),failing_seven=src[c]+[25]);
                        if minimum:
                            from ramsey_slide_minimum_reads import analyze as read_cost
                            read_cost(ctx,cs,starts,tris,union,solve,replay,view,ct,examples)
                        return False
                    tag='direct_guarantee' if direct else 'joint_guarantee';ct[tag]+=1;ct[tag+'_reads_saved']+=union.bit_count()
                    if tag not in examples:
                        notes=[]
                        for c in cs:
                            a=next((a for a in starts if not a&~c),None);core=[a] if a is not None else list(starts)
                            if a is None:
                                for b in sorted(starts,key=lambda k:-k.bit_count()):
                                    cand=[t for t in core if t!=b]
                                    if solve([t&~c for t in cand],tris) is None:core=cand
                            notes.append(dict(slide=dict(seven=src[c]+[25],needs=view(c)),start=[dict(source=starts[t],needs=view(t)) for t in core]))
                        examples[tag]=dict(contacts=ctx,reasons=notes)
                    return 'guaranteed'
                tag='starting_constraints'
            ct[tag]+=1;ct[tag+'_reads_saved']+=union.bit_count()
            if tag not in examples:
                core=list(ss)
                for c in sorted(ss,key=lambda x:-x.bit_count()):
                    cand=[k for k in core if k!=c]
                    if solve(cand,tris) is None:core=cand
                examples[tag]=dict(contacts=ctx,clauses=[dict(source=ss[k],red_options=view(k)) for k in core])
            return True
        return test
    baseline=score(n,build);out=dict(record=baseline['record'],path=baseline['path'],baseline=baseline['counts'],counts=ct,examples=examples);print('extension',n,ct,flush=True);return out
if __name__=='__main__':
    import sys
    minimum='--minimum' in sys.argv;acceptance=minimum or '--acceptance' in sys.argv;result=[];dest=T/('ramsey_slide_minimum_reads.json' if minimum else 'ramsey_slide_acceptance_ceiling.json' if acceptance else 'ramsey_slide_red_conflict.json')
    for n in range(1,6 if minimum else 5 if acceptance else 4):result.append(analyze(n,acceptance,minimum));dest.write_text(json.dumps(result,indent=1)+'\n')
