"""Project each named old edge/six to a constraint on the contacts of site 12. No target-to-retained color read. Extract small contradictory subsets under branch hypotheses."""
from itertools import combinations
from ramsey_three_growth_predictions import T,CAT,json,decode

def make_rules(ref):
    p=ref['path'];x=ref['target'];ctx=dict(ref['ctx']);g=decode((CAT/'r37_22.g6').read_text().splitlines()[ref['record']]);ports=list(range(22,26));unknown=list(ctx)+ports;vs=p+unknown;redpath={v for v in p if g[x]>>v&1};clauses={}
    for arm,j,c in [('start4',None,4),('start6',None,6)]+[(str(j),j,4) for j in ref['legal_ports']]:
        h={v:set() for v in vs}
        for a,b in combinations(p+list(ctx),2):
            if g[a]>>b&1:h[a].add(b);h[b].add(a)
        for t,(a,b) in enumerate([(1,5),(2,5),(1,c),(2,c)]):
            v=22+t
            for w in [p[a-1],p[b-1],p[6 if v==j else 7]]+[w for w,m in ctx.items() if m>>t&1]:h[v].add(w);h[w].add(v)
        rules={}
        for k in (2,6):
            for q in combinations(vs,k):
                if k==2 and not(q[1] in h[q[0]] and set(q).intersection(p)<=redpath):continue
                if k==6 and (set(q)&redpath or any(b in h[a] for a,b in combinations(q,2))):continue
                sub=tuple(sorted(set(q)&set(unknown)));rules.setdefault((k,sub),dict(graph=arm,witness=sorted(q),kind='not_all_red' if k==2 else 'some_red',contacts=sub))
        clauses[arm]=rules
    return clauses,unknown,redpath

def main():
    ref=json.loads((T/'ramsey_one_read_switch_witness.json').read_text());clauses,unknown,redpath=make_rules(ref);p=ref['path'];ctx=dict(ref['ctx']);ports=list(range(22,26));U=(1<<128)-1;R={v:sum(1<<s for s in range(128) if s>>i&1) for i,v in enumerate(unknown)}
    def models(key):
        k,sub=key;z=0 if k==6 else U
        for v in sub:z=(z|R[v]) if k==6 else (z&R[v])
        return z if k==6 else U^z
    def trace(arms,red,blue):
        init=U
        for v in red:init&=R[v]
        for v in blue:init&=~R[v]
        cs={}
        for a in arms:
            for k,w in clauses[a].items():cs.setdefault(k,w)
        def survivors(keys):
            z=init
            for k in keys:z&=models(k)
            return z
        core=list(cs)
        if survivors(core):return None
        for k in sorted(cs,key=lambda k:(len(k[1]),k),reverse=True):
            cand=[h for h in core if h!=k]
            if not survivors(cand):core=cand
        assert all(survivors(h for h in core if h!=k) for k in core);return [cs[k] for k in core]
    start=['start4','start6'];out=dict(path=p,red_path=sorted(redpath),proofs={})
    for arms,red,blue in [(start,[],[6,7]),(start+['23'],[],[7])]+[(start+[str(j)],[7],[6]) for j in (24,25)]:
        out['proofs'][str((arms,red,blue))]=trace(arms,red,blue)
    # Restore each omitted site independently; use port projections with a common mask on both starts.
    ablations=[]
    for keep in ([7],[4,7],[6,7],[4,6,7]):
        for pat in range(1<<len(keep)):
            red=[v for i,v in enumerate(keep) if pat>>i&1];ms={}
            for j in ref['legal_ports']:
                keys={k for a in start+[str(j)] for k,w in clauses[a].items() if set(k[1])<=set(keep+ports)};z=U
                for k in keys:z&=models(k)
                ms[j]=[m for m in range(16) if z>>(sum((v in red)<<i for i,v in enumerate(unknown[:3]))+(m<<3))&1]
            ablations.append(dict(keep=keep,red=red,masks=ms))
    for row in ablations[-8:]:
        s=sum(1<<list(ctx).index(v) for v in row['red']);assert sorted((j,m) for j,ms in row['masks'].items() for m in ms)==[tuple(z) for z in ref['actions'].get(str(s),[])]
    out['ablations']=ablations;(T/'ramsey_switch_clause_trace.json').write_text(json.dumps(out,indent=2)+'\n');print(out['proofs']);print([(z['keep'],z['red'],[j for j,m in z['masks'].items() if m]) for z in ablations])
if __name__=='__main__':main()
