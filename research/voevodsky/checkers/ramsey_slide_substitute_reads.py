"""Enumerate all exterior colors for the two archived pivotal-gap examples."""
import json
from itertools import combinations
from ramsey_slide_hidden_link_queries import CAT,T,decode
from ramsey_retention_slice import check


def audit(row):
    p=row['path']; ex=row['examples']['pivotal_gap']; ctx=dict(ex['contacts']); ports=list(range(22,26)); g=decode((CAT/'r37_22.g6').read_text().splitlines()[row['record']]); sites=p+list(ctx)+ports; v=sum(1<<i for i in sites); edges=list(combinations(sorted(ctx),2)); base=[]
    def join(h,i,j):h[i]|=1<<j;h[j]|=1<<i
    for col,end in [(4,8),(6,8),(4,7)]:
        h=[0]*26
        for i in p:
            for j in p+list(ctx):
                if g[i]>>j&1:join(h,i,j)
        for t,cols in enumerate([(1,5,8),(2,5,8),(1,col,8),(2,col,end)]):
            for c in cols:join(h,ports[t],p[c-1])
            for i,m in ctx.items():
                if m>>t&1:join(h,ports[t],i)
        base.append(h)
    yes=[];no=[]
    for m in range(1<<len(edges)):
        hs=[h[:] for h in base]
        for k,(i,j) in enumerate(edges):
            if m>>k&1:
                for h in hs:join(h,i,j)
        if all(check(h,v,3,7) for h in hs[:2]):(yes if check(hs[2],v,3,7) else no).append(m)
    diffs={a^b for a in yes for b in no};assert diffs and 0 not in diffs
    def reads(mask):return [e for k,e in enumerate(edges) if mask>>k&1]
    for k in range(len(edges)+1):
        opts=[s for ix in combinations(range(len(edges)),k) if all((s:=sum(1<<i for i in ix))&d for d in diffs)]
        if opts:break
    return dict(record=row['record'],ctx=ex['contacts'],success=len(yes),failure=len(no),original=ex['minimum'],minimum_sets=[reads(m) for m in opts],single_link_controls=[reads(d)[0] for d in sorted(diffs) if d.bit_count()==1],minimum_changes=min(d.bit_count() for d in diffs))

if __name__=='__main__':
    out=[audit(row) for row in json.loads((T/'ramsey_slide_minimum_reads.json').read_text()) if 'pivotal_gap' in row['examples']];(T/'ramsey_slide_substitute_reads.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
