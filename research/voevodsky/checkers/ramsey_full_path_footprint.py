"""All exterior edges hidden at generation. A red CNF clause hits a possible blue seven; a blue clause breaks a possible triangle. Restriction to a labeled catalogue record is used only to read the frozen display and score after the search."""
from ramsey_path_square_four_port import CAT,T,decode,check,combinations,json
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

def run():
    prev=json.loads((T/'ramsey_unused_rank_omitted_sites.json').read_text());sel=prev['selection'];p=sel['path'];line=(CAT/sel['catalogue']).read_text().splitlines()[sel['record']];g=decode(line);I=list(range(len(g)));P=set(p);V=sorted(set(I)-P);F=[{j for j in p if m>>j&1} for m in g];del g;E=list(combinations(V,2));bit=lambda u,v:1<<E.index(tuple(sorted((u,v))));idx=[E.index(tuple(x['sites'])) for x in prev['old_pairs']];forbid=sum(bit(x,y) for x,y in E if F[x]&F[y]);pos=set();neg=set(1<<k for k in range(len(E)) if forbid>>k&1)
    for a,b,c in combinations(V,3):
        m=bit(a,b)|bit(a,c)|bit(b,c)
        if not m&forbid:neg.add(m)
    for size in range(8):
        for q in combinations(V,size):
            available=P-set.union(set(),*(F[x] for x in q));t=next((s for s in combinations(available,7-size) if all(b not in F[a] for a,b in combinations(s,2))),None)
            if t is not None:pos.add(sum(bit(x,y) for x,y in combinations(q,2))&~forbid)
    minimal=[]
    for m in sorted(pos,key=lambda m:(m.bit_count(),m)):
        if not any(c&m==c for c in minimal):minimal.append(m)
    assert len(E)==91 and all(minimal);red0=blue0=0;unit_rounds=[]
    while True:
        ur=ub=0
        for c in minimal:
            m=c&~blue0
            if not c&red0 and m.bit_count()==1:ur|=m
        for c in neg:
            m=c&~red0
            if not c&blue0 and m.bit_count()==1:ub|=m
        if not ur|ub:break
        assert not ur&ub;red0|=ur;blue0|=ub;unit_rounds.append([ur.bit_count(),ub.bit_count()])
    raw=[('+',c) for c in minimal]+[('-',c) for c in sorted(neg)];inp=str(len(E))+'\n'+' '.join(map(str,idx))+'\n'+''.join(f'{k} {m}\n' for k,m in raw);models=[];done=None
    with TemporaryDirectory() as td:
        exe=Path(td)/'solve.exe';subprocess.run(['rustc','--edition=2021','-O',str(Path(__file__).with_name('ramsey_footprint_dpll.rs')),'-o',str(exe)],check=True);out=subprocess.run([str(exe)],input=inp,capture_output=True,text=True,check=True,timeout=120).stdout
    for l in out.splitlines():
        k,*vs=l.split();vs=list(map(int,vs));
        if k=='done':done=vs;continue
        key,num,red,always,sometimes=vs;h={i:F[i].copy() for i in I}
        for v in V:
            for j in F[v]:h[j].add(v)
        for i,(u,v) in enumerate(E):
            if red>>i&1:h[u].add(v);h[v].add(u)
        assert all((h[i]&P)==F[i] for i in I) and not any(check(h,1).values()) and all((red>>v&1)==(key>>i&1) for i,v in enumerate(idx));models.append(dict(key=key,count=num,witness=[list(e) for i,e in enumerate(E) if red>>i&1],always=always,sometimes=sometimes))
    assert done and models;always=(1<<91)-1;sometimes=0
    for m in models:always&=m.pop('always');sometimes|=m.pop('sometimes')
    g=decode(line);record=sum(1<<i for i,(u,v) in enumerate(E) if g[u]>>v&1);assert all(record&c for c in minimal) and all(c&~record for c in neg);witness_key=sum((record>>v&1)<<i for i,v in enumerate(idx));assert any(m['key']==witness_key for m in models);res=dict(selection=sel,target_pairs=[E[v] for v in idx],unit_rounds=unit_rounds,unit_target_colors=['R' if red0>>v&1 else 'B' if blue0>>v&1 else '?' for v in idx],variable_links=[e for i,e in enumerate(E) if (sometimes^always)>>i&1],fixed_blue_by_path=forbid.bit_count(),positive_clauses=len(minimal),negative_clauses=len(neg),search_nodes=done[0],rejected=done[1],model_count=sum(m['count'] for m in models),models=models,actual_key=witness_key,always_red=[e for i,e in enumerate(E) if always>>i&1],always_blue=[e for i,e in enumerate(E) if not sometimes>>i&1]);(T/'ramsey_full_path_footprint.json').write_text(json.dumps(res,indent=1)+'\n');print({k:v for k,v in res.items() if k not in ('models','always_red','always_blue')},[(m['key'],m['count']) for m in models],len(res['always_red']),len(res['always_blue']))
if __name__=='__main__':run()
