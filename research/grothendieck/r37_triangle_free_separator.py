"""Repeat the fixed selector with seed 419, require identical nonempty singleton panels and no marked triangle on either repair. First separator in previous 2M budget. Independent child and blade checks after selection."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run as compile_cmd,check_output
from ast import literal_eval
import re,os
from r37_seam_blade_holdout import *

def search():
 s=Path(__file__).with_name('r37_visible_exchange.rs').read_text().replace('173u64','419u64').replace('if tot(b)!=s','if (0..8).any(|z|(a[z]^b[z])&single!=0)').replace('let diff=(a[z]^b[z])&double;', 'let diff=(a[z]^b[z])&double&clean[z]&!(sub[es[r.0]]|sub[es[r.1]]|sub[es[t.0]]|sub[es[t.1]]);');
 with TemporaryDirectory() as root:
    src=Path(root)/'sel.rs';exe=Path(root)/('sel.exe' if os.name=='nt' else 'sel');src.write_text(s);compile_cmd(['rustc','-O',str(src),'-o',str(exe)],check=True);return check_output([str(exe)],text=True).strip()
if __name__=='__main__':
 line=search();print(line,flush=True);match=re.fullmatch(r'draw (\d+) rows (\[.*\]) repair codes (\d+) (\d+) singles (\d+) gap (\d+) markmask (\d+)',line)
 if match:
    _,masks,c,d,_,gg,mm=match.groups();g=int(gg);m=tuple(i for i in range(5) if int(mm)>>i&1);rows=tuple(tuple(i for i in range(9) if x>>i&1) for x in literal_eval(masks));cols=(int(c),int(d));f=FunctionType(predict.__code__,{**predict.__globals__,'S':rows,'P':P+one});raw=[f(z,g,m,C) for z in cols];r=reader(rows);scores=[[r(z,h,t) for h,t in panel] for z in cols];print('locked',rows,m,raw,flush=True);assert all(not tri for tri,alpha in raw) and (raw[0][1]>=7)!=(raw[1][1]>=7)
    for z,ds in zip(cols,scores):
        assert check(graph(9,rows,z),16383,3,7) and all(not check(graph(9,rows,z^(1<<k)),16383,3,7) for k in range(10) if z>>k&1)
        assert ds==[direct(rows,z,h,t) for h,t in panel];print([P[k] for k in range(10) if z>>k&1],sum(v for (_,t),v in zip(panel,ds) if len(t)==2))
        if not r(z,g,m):
            a=graph(10,[(*s,g) if i in m else s for i,s in enumerate(grow(rows,g))],z);print('first independent seven (child path 0..9, ports 10..14)',next(t for t in combinations(range(15),7) if all(not (a[i]>>j&1) for i,j in combinations(t,2))))
    for p in permutations(range(5)):
     for flip in (0,1):
      rr=tuple(tuple(sorted(8-x if flip else x for x in rows[p[k]])) for k in range(5));rd=reader(rr);tt=tuple(sorted(p.index(i) for i in m));hh=9-g if flip else g
      for z in cols:
        zz=sum(1<<k for k,(i,j) in enumerate(P) if z>>P.index(tuple(sorted((p[i],p[j]))))&1);assert rd(zz,hh,tt)==r(z,g,m)
    print('240 individual and 480 relabeled verdicts verified')
