"""Explain the first archived 183 switch having a failed motif nominee in its context. Minimum-cardinality clause covers of the 16 mask failures, not just deletion-minimal cores."""
from ramsey_switch_clause_trace import make_rules,combinations,T,CAT,json,decode
from ramsey_three_growth_predictions import measure,model

def run(n,p,g,data,ext,rows,single,prior):
    archive=next(r for r in json.loads((T/'ramsey_switch_mask_intersections.json').read_text()) if r['record']==n);traces=archive['examples']['switch_traces'];notes=[]
    for t in traces:
        ctx=dict(t['ctx']);vs=list(ctx);js=[22+j for j in prior if data[tuple(ctx.items())]>>j&1];motifs={};rules={}
        for x in sorted(set(range(22))-set(vs+p)):
            ref=dict(record=n,path=p,target=x,ctx=list(ctx.items()),legal_ports=js);cs,_,_=make_rules(ref);rules[x]=cs
            for v in vs:motifs[x,v]=[(u,w) for u in vs for w in vs if u!=w and (6,tuple(sorted([v,u]))) in cs['start4'] and g[v]>>w&1]
        bad=max(motifs,key=lambda z:len(motifs[z]));notes.append(dict(ctx=t['ctx'],max_score=len(motifs[bad])))
        if len(notes)==1:backup=t,ctx,vs,js,motifs,rules
        if motifs[bad]:break
    else:
        # All abstain. Use first archived context, same target, first nonworking read.
        t,ctx,vs,js,motifs,rules=backup;working_reads={a['link'] for a in traces if a['ctx']==t['ctx'] and a['site']==t['site']};bad=(t['site'],next(v for v in vs if v not in working_reads))
    def explain(z):
        x,v=z;i=vs.index(v);cs=rules[x];start=['start4','start6'];actions={};proofs={};domain=[];cert={};wstart={}
        for s in range(8):
            def covers(arms):
                failed={}
                for a in arms:
                    for key,w in cs[a].items():
                        k,sub=key;bits=0
                        for m in range(16):
                            def red(y):return (m>>(y-22)&1) if y>=22 else s>>vs.index(y)&1
                            if (all(map(red,sub)) if k==2 else not any(map(red,sub))):bits|=1<<m
                        if bits:failed.setdefault(bits,w)
                bad=0
                for b in failed:bad|=b
                if bad!=65535:return [m for m in range(16) if not bad>>m&1],None
                # Dynamic programming over masks excluded by the selected constraints.
                best={0:()}
                for b in failed:
                    for prev,sel in list(best.items()):
                        nxt=prev|b
                        if nxt not in best or len(sel)+1<len(best[nxt]):best[nxt]=sel+(b,)
                return [],[failed[b] for b in best[65535]]
            masks,pr=covers(start)
            if not masks:wstart[s]=pr;continue
            domain.append(s);actions[s]=[];proofs[s]={}
            for j in js:
                ms,pr=covers(start+[str(j)]);actions[s]+=[(j,m) for m in ms];
                if pr:proofs[s][j]=pr
        for j in js:
            cores=[(len(ps[j]),s,ps[j]) for s,ps in proofs.items() if j in ps];cert[j]=min(cores,key=lambda r:(r[0],r[1])) if cores else None
        parts=[[set(a) for s,a in actions.items() if s>>i&1==k] for k in range(2)];br=[sorted(set.intersection(*q)) if q else [] for q in parts];return dict(site=x,read=v,motifs=motifs[z],start_failures=wstart,domain=domain,actions=actions,branches=br,minimum_port_exclusions=cert,exclusions_by_pattern=proofs)
    win=explain((t['site'],t['link']));loss=explain(bad);assert {str(s):list(map(list,a)) for s,a in win['actions'].items()}=={s:sorted(a,key=lambda z:(js.index(z[0]),z[1])) for s,a in t['actions'].items()};return dict(record=n,path=p,ctx=t['ctx'],ports=js,matched=notes,nomination_made=bool(motifs[bad]),working=win,control=loss)
if __name__=='__main__':
    r=measure(183,json.loads(model.read_text())['veto']['order'],preoffer=run);(T/'ramsey_switch_matched_trace.json').write_text(json.dumps(r,indent=2)+'\n');print({k:v for k,v in r.items() if k not in ('working','control')});
    for k in ('working','control'):
        v=r[k];print(k,{h:b for h,b in v.items() if h not in ('exclusions_by_pattern','start_failures')});print('first start failure',next(iter(v['start_failures'].items()),None))
