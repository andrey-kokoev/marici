"""Compress the established top signs as an ordered list of geometric conditions."""
import json
from pathlib import Path
from itertools import combinations
from check_no_left_segment_tree import FILE as TREE
FILE=TREE.with_name('no_left_segment_list.json')

def certify(groups,features,masks,build,witness):
    chosen=json.loads(TREE.read_text())['features'];idx=[features.index(tuple(z)) for z in chosen];names=chosen+[['cut',s] for s in ('P','S','N','mid','extra')]
    rows=sorted({(tuple(key[i] for i in idx)+tuple(map(int,tag)),v) for tag,ss in groups.items() for v,ks in enumerate(ss) for key in ks});allbits=(1<<len(rows))-1;pos=sum(1<<i for i,(_,v) in enumerate(rows) if v);neg=allbits^pos
    import sys
    if '--exceptions' in sys.argv:
        from check_no_left_crossing_exceptions import audit
        audit(rows,names,build)
    cc=names.index(['cross',2]);same={}
    for x,v in rows:same.setdefault(x[:cc]+x[cc+1:],{})[x[cc]]=v
    for before,after in ((0,1),(1,0),(0,0),(1,1)):
        ex=[k for k,vs in same.items() if vs.get(1)==before and vs.get(-1)==after];print('Crossing changes',before,'to',after,':',len(ex),'contexts',ex[:1])
    report={}
    for (tag,key,val),ex in witness.items():
        if tuple(key[i] for i in idx[:-1])==(-1,)*7:
            q=tag,key[idx[-1]];assert val==((key[idx[-1]]>0)^tag[0]);report.setdefault(q,ex)
    assert len(report)==4;print('Opposite crossing responses:',report)
    if build:
        atoms=[]
        for i in range(len(names)):
            vals=sorted({x[i] for x,_ in rows})
            for v in vals:
                mask=sum(1<<j for j,(x,_) in enumerate(rows) if x[i]==v);atoms.append(((i,'=',v),mask))
                if len(vals)>2:atoms.append(((i,'!',v),allbits^mask))
        clauses={}
        for size in (1,2,3):
            for a in combinations(atoms,size):
                if len({p[0] for p,_ in a})!=size:continue
                m=allbits
                for _,k in a:m&=k
                if m and m not in clauses:clauses[m]=[p for p,_ in a]
        def fit(weight):
            left=allbits;rules=[]
            while left&pos and left&neg:
                best=None
                for m,ps in clauses.items():
                    live=m&left
                    if not live or live&pos and live&neg:continue
                    score=live.bit_count()/(len(ps)**weight)
                    if best is None or score>best[0]:best=score,ps,live
                if best is None:return None
                _,ps,live=best;rules.append([ps,int(bool(live&pos))]);left^=live
            return rules+[[[],int(bool(pos&left))]]
        fits=[r for w in (0,.5,1,1.5,2,3,5) if (r:=fit(w))];rules=min(fits,key=lambda r:(len(r),sum(len(ps) for ps,_ in r)));FILE.write_text(json.dumps({'names':names,'rules':rules},separators=(',',':'))+'\n')
    cert=json.loads(FILE.read_text());assert cert['names']==names;rules=cert['rules'];assert rules[-1][0]==[]
    for x,v in rows:
        ans=next(s for ps,s in rules if all((x[i]==z)==(op=='=') for i,op,z in ps));assert ans==v
    print('Verified',len(rows),'distinct input rows;',len(rules)-1,'rules plus default;',sum(len(ps) for ps,_ in rules),'literal tests.')
