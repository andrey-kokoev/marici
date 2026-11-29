"""Allocate cases on the two named safe cuts only. Group complete displays prior to the joint test. Do not score an exterior repair before saving the selection."""
from ramsey_three_row_order import *
from ramsey_retention_slice import has
from collections import defaultdict
from pathlib import Path
import struct,shutil,tempfile,subprocess
O=T/'ramsey_joint_trap_visible.json';P=T/'ramsey_joint_trap_repair_commit.json';F=(1<<27)-1

def select():
    with tempfile.TemporaryDirectory() as td:
        td=Path(td);src=Path(__file__).with_name('ramsey_joint_cut_census.rs');exe=td/'census.exe';subprocess.run(['rustc','--edition=2021','-O',str(src),'-o',str(exe)],check=True);data=td/'catalog.g6'
        with gzip.open(CAT/'r38_27.g6.gz','rb') as f,data.open('wb') as h:shutil.copyfileobj(f,h)
        with data.open('rb') as f:lines=subprocess.run([str(exe),'select-two'],stdin=f,check=True,capture_output=True).stdout.splitlines()
        ps=[tuple(map(int,l.split())) for l in lines];assert ps==sorted(ps);ns={p[0] for p in ps}
        with data.open() as f:gs={n:decode(l.strip()) for n,l in enumerate(f) if n in ns}
    return gs,ps

def replay(g,p):
    n,z,A,B,D,f,s=p;assert any((x['z'],x['A'],x['B'],x['D'],x['cols'][3],x['cols'][1])==p[1:] for x in panels(g));h=g[:];vs=[j for j in range(27) if j!=z];assert all(coreok(g,z,[(A,j)],[]) for j in (f,s));
    for j in (f,s):h[A]^=1<<j;h[j]^=1<<A
    w=bad(h,vs);assert all(len(q)==8 and {A,f,s}<=set(q) for q in w);return w

def run():
    gs,ps=select();groups=defaultdict(list);res={};tab=Counter();ver={};fix=None;fail=None
    for p in ps:
        n,z,A,B,D,f,s=p;g=gs[n];N=g[z];groups[z,A,B,D,N,struct.pack('<27I',*(m&N for m in g))].append(p)
    for p in ps:
        n,z,A,B,D,f,s=p;g=gs[n];N=g[z];one=N&g[A]&g[B]&g[D];assert one.bit_count()==1;single=any((m&N)==one for m in g);trap=has([~v for v in g],F&~((1<<z)|g[A]|g[f]|g[s]),5);tab[str((single,trap))]+=1;assert not single or trap;ver[p]=trap
        if trap and not single and fail is None:fail=p
        if trap and fix is None and n!=6714:
            outside=sites(F&~(N|1<<z));adds=[(i,j) for i,j in combinations(outside,2) if not ((g[i]>>j)&1 or g[i]&g[j])];
            if adds:fix=p;P.write_text(json.dumps(dict(panel=p,permitted=adds),indent=1)+'\n')
    res.update(eligible=len(ps),singleton_trap_counts=tab,distinct_displays=len(groups),repeated_groups=sum(len(v)>1 for v in groups.values()));mix=0;example=None
    for v in groups.values():
        if len({ver[p] for p in v})!=2:continue
        mix+=1
        if example is None:
            x,y=(next(p for p in v if ver[p]==b) for b in (False,True));gx,gy=gs[x[0]],gs[y[0]];example=dict(clear=x,trap=y,clear_eights=replay(gx,x),trap_eights=replay(gy,y),source_difference=[(i,j,(gx[i]>>j)&1,(gy[i]>>j)&1) for i,j in combinations(range(27),2) if (gx[i]^gy[i])>>j&1]);assert not example['clear_eights'] and example['trap_eights']
    res.update(mixed_groups=mix,opposite=example)
    if fail:
        g=gs[fail[0]];_,z,A,B,D,f,s=fail;rows=[sites(m&g[z]) for m in g];res['no_singleton']=dict(panel=fail,column1=sites(g[z]&g[A]&g[B]&g[D]),projections=rows,eights=replay(g,fail));assert res['no_singleton']['eights']
    if fix:
        p=fix;n,z,A,B,D,f,s=p;g=gs[n];ws=replay(g,p);adds=json.loads(P.read_text())['permitted'];scores=[]
        for i,j in adds:
            h=g[:];h[i]|=1<<j;h[j]|=1<<i;assert check(h,F,3,8) and all(x&g[z]==y&h[z] for x,y in zip(g,h));remaining=[q for q in ws if not {i,j}<=set(q)];assert replay(h,p)==remaining;scores.append(dict(edge=[i,j],remaining=len(remaining),miss=remaining[:1]))
        res['repair']=dict(panel=p,eights=ws,scores=scores)
    O.write_text(json.dumps(res,indent=1)+'\n');print('counts',len(ps),tab,len(groups),mix);print('collision',example);print('missing',fail,'first repair',fix,res.get('repair',{}).get('scores'))
if __name__=='__main__':run()
