"""An in-place continuation, not an extra probe. Role labels permanent on both arms: 22=start,23=first,24=second,25=both. Use exact old labels even if previous result sorted ports differently."""
from ramsey_path_square_four_port import CAT,T,decode,check,json
from collections import Counter

def run():
    sel=json.loads((T/'ramsey_path_square_selection.json').read_text());path=sel['path'];g=decode((CAT/sel['catalogue']).read_text().splitlines()[sel['record']]);ext=sorted(set(range(len(g)))-set(path));ports=[22,23,24,25];p7,p8=path[6:8];
    def graph(c,x,mask):
        v=path+([x] if x is not None else []);h={i:{j for j in v if g[i]>>j&1} for i in v};rows=[(1,5,8),(2,5,8),(1,c,8),(2,c,8)]
        for b,(j,row) in enumerate(zip(ports,rows)):
            h[j]={path[i-1] for i in row};
            if x is not None and mask>>b&1:h[j].add(x)
            for i in h[j]:h[i].add(j)
        return h
    def move(h):
        h={i:v.copy() for i,v in h.items()};assert p8 in h[25] and p7 not in h[25];h[p8].remove(25);h[25].remove(p8);h[p7].add(25);h[25].add(p7);return h
    ct=Counter();sites={};records=[];bare=None
    for x in [None]+ext:
        for mask in range(1 if x is None else 16):
            arms=[graph(c,x,mask) for c in (4,6)]
            if any(any(check(h,1).values()) for h in arms):continue
            after=[check(move(h)) for h in arms];legal=[not any(w.values()) for w in after];assert not legal[1] and sorted([25,path[5],p7]) in after[1]['red'];rec=dict(x=x,contacts=[j for b,j in enumerate(ports) if mask>>b&1],legal=legal,left=after[0],right_triangle=sorted([25,path[5],p7]));
            if x is None:bare=rec;continue
            ct[str(legal)]+=1;sites.setdefault(x,Counter())[str(legal)]+=1;records.append(rec)
    assert bare is not None;out=dict(selection=sel,role_order=['start','first slide only','second slide only','both slides'],ports=ports,edit=dict(site=25,remove=p8,add=p7),bare=bare,eligible_contexts=len(records),site_counts=sites,counts=ct,contexts=records);(T/'ramsey_unused_rank_continuation.json').write_text(json.dumps(out,indent=1)+'\n');print('bare',bare,'contexts',ct,sites);print('first fails',next((r for r in records if not r['legal'][0]),None))
if __name__=='__main__':run()
