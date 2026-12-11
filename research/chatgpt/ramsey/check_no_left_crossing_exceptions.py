"""Cover errors of the contact-crossing parity by unordered geometric conditions."""
from itertools import combinations
from collections import Counter,defaultdict
from pathlib import Path
import json
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF
FILE=Path(__file__).with_name('no_left_crossing_exceptions.json')

def audit(rows,names,build,variant=None):
    path=FILE if variant is None else FILE.with_name(f'no_left_{variant}_exceptions.json')
    ci=names.index(['cross',2]);pi=names.index(['cut','P']);X=[x for x,v in rows];n=len(X);U=(1<<n)-1
    err=[v^((x[ci]>0)^bool(x[pi])) for x,v in rows];E=sum(1<<i for i,b in enumerate(err) if b);good=U^E;print('Baseline errors:',sum(err),'/',n,'boundary:',sum(x[ci]==0 for x in X));
    for keep in ([i for i in range(8) if i!=ci],list(range(8))):
        counts=defaultdict(Counter)
        for x,b in zip(X,err):counts[tuple(x[i] for i in keep)][b]+=1
        print('Minimum errors after arbitrary segment-only correction on',len(keep),'readings:',sum(min(c[0],c[1]) for c in counts.values()))
    cols=[{y:sum(1<<j for j,x in enumerate(X) if x[i]==y) for y in {x[i] for x in X}} for i in range(len(names))]
    if build:
        # Two errors cannot share a pure box if their smallest box contains a good row.
        ei=[i for i,b in enumerate(err) if b];edges=[]
        for a,b in combinations(ei,2):
            m=good
            for j,col in enumerate(cols):m&=col[X[a][j]]|col[X[b][j]]
            if m:edges.append((a,b))
        # Find a clique greedily; the resulting packing is checked on replay.
        neigh={a:set() for a in ei}
        for a,b in edges:neigh[a].add(b);neigh[b].add(a)
        packs=[]
        for a in ei:
            pack=[a];pool=neigh[a].copy()
            while pool:
                b=max(pool,key=lambda x:len(pool&neigh[x]));pack.append(b);pool&=neigh[b]
            packs.append(pack)
        pack=max(packs,key=len);print('Packing:',len(pack),flush=True)
        # Grow distinct row masks in increasing number of literals. Stop growing pure boxes.
        atoms=[]
        for j,col in enumerate(cols):
            for v,m in col.items():
                atoms.append(((j,'=',v),m))
                if len(col)>2:atoms.append(((j,'!',v),U^m))
        levels={U:()};seen={U};pure={}
        while levels:
            nxt={}
            for m,ps in levels.items():
                for p,h in atoms:
                    z=m&h
                    if not z&E or z in seen:continue
                    seen.add(z)
                    if z&good:nxt[z]=ps+(p,)
                    else:pure[z]=ps+(p,)
            levels=nxt
        opts=sorted(pure,key=int.bit_count,reverse=True);cover=[]
        for m in opts:
            if not any(m&h==m for h in cover):cover.append(m)
        print('Maximal pure boxes:',len(cover),flush=True)
        w=WCNF()
        for i in ei:w.append([j+1 for j,m in enumerate(cover) if m&(1<<i)])
        for j in range(len(cover)):w.append([-j-1],weight=1)
        with RC2(w) as s:model=set(s.compute());boxes=[pure[m] for j,m in enumerate(cover,1) if j in model]
        path.write_text(json.dumps({'pack':pack,'boxes':boxes},separators=(',',':'))+'\n')
    r=json.loads(path.read_text());pack=r['pack'];assert all(err[i] for i in pack) and len(pack)==len(set(pack))
    for a,b in combinations(pack,2):assert any(not e and all(z in (u,v) for z,u,v in zip(x,X[a],X[b])) for x,e in zip(X,err))
    for x,b in zip(X,err):assert bool(b)==any(all((x[j]==v)==(op=='=') for j,op,v in ps) for ps in r['boxes'])
    print('Verified unordered boxes:',len(r['boxes']),'necessary:',len(pack))
