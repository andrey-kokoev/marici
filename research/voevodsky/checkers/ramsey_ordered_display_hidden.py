"""Group full labeled displays before evaluating any graph move. Same vertex ID in both members of a group, not just equal red counts."""
from ramsey_three_row_order import *
from collections import defaultdict
OUT=T/'ramsey_ordered_display_hidden.json';PRE=T/'ramsey_ordered_display_commit.json'
def run():
    gs={};groups=defaultdict(list);first=None
    with gzip.open(CAT/'r38_27.g6.gz','rt') as f:
        for n,line in enumerate(islice(f,4097,8193),4097):
            g=decode(line.strip());gs[n]=g
            if first is None:
                p=next(panels(g),None)
                if p is not None:first=dict(record=n,**p)
            for z,N in enumerate(g):
                if N.bit_count()==7:groups[z,N,tuple(m&N for m in g)].append(n)
    def edges(p):
        _,s,_,f,e=p['cols'];return [(p['A'],f),(p['A'],s),(p['B'],s)]
    a,b,c=edges(first);commit=dict(first=first,single=[a,b,c],named=[a,b],control=[a,c],groups=len(groups),repeated=sum(len(ns)>1 for ns in groups.values()));PRE.write_text(json.dumps(commit,indent=1)+'\n');print('commit',commit,flush=True)
    first_collision=None;rep_panels=0;tri=lambda g,z,A,f,e:g[A]&g[e]&~((1<<z)|(1<<f))
    for (z,N,rows),ns in groups.items():
        if len(ns)<2:continue
        # Panels depend only on displayed incidences at this z. Other roots in representative not used.
        for p in panels(gs[ns[0]]):
            if p['z']!=z:continue
            rep_panels+=1;_,s,_,f,e=p['cols'];A=p['A'];arms={}
            for n in ns:
                m=tri(gs[n],z,A,f,e);arms.setdefault(bool(m),(n,sites(m)))
            if len(arms)==2 and first_collision is None:
                first_collision=dict(panel=p,anchors=sites(N),display=[sites(m) for m in rows],clear=arms[False],blocked=arms[True]);assert not set(arms[True][1])&set(sites(N))
    out=dict(commit=commit,compared_repeated_panels=rep_panels,collision=first_collision);w=None;count=Counter()
    for n,g in gs.items():
        for p in panels(g):
            A,z=p['A'],p['z'];_,s,_,f,e=p['cols'];m=tri(g,z,A,f,e);assert m==tri(g,z,A,s,e);count['panels']+=1
            if m:continue
            oks=[coreok(g,z,[(A,j)],[(A,e)]) for j in [f,s]];count[str(oks)]+=1
            if oks==[True,False] and w is None:
                h=g[:];
                for j in [s,e]:h[A]^=1<<j;h[j]^=1<<A
                ws=bad(h,[i for i in range(27) if i!=z]);assert ws and all(len(q)==8 for q in ws);w=dict(record=n,panel=p,control_blue_eight=ws[0])
    out.update(triangle_counts=count,triangle_counterexample=w);z=first['z'];g=gs[first['record']];vs=[j for j in range(27) if j!=z];out['cut_tests']={}
    for name,ed in [('first',[a]),('second',[b]),('other',[c]),('named',[a,b]),('control',[a,c])]:
        h=g[:];
        for i,j in ed:assert h[i]>>j&1;h[i]^=1<<j;h[j]^=1<<i
        ws=bad(h,vs);out['cut_tests'][name]=dict(eights=len(ws),example=ws[:1]);assert all(len(q)==8 for q in ws)
    OUT.write_text(json.dumps(out,indent=1)+'\n');print({k:v for k,v in out.items() if k not in ['commit','collision']});print('collision',first_collision and (first_collision['clear'],first_collision['blocked'],first_collision['panel']))
if __name__=='__main__':run()
