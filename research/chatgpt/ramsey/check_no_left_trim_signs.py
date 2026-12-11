"""Trim a resolution proof to a small bank of reusable sign requirements."""
import sys,json
from check_no_left_short_clauses import run
from check_no_left_reused_clauses import instance,explain,verify,FILE

def build():
    src,targets=instance();_,order,proof=run(3);idx={frozenset(c):i for i,c in enumerate(src)};sources={idx[z] for z in order if len(proof[z])==2};base=[(i,list(src)[i]) for i in sorted(sources)]
    lemmas=[tuple(sorted(z)) for z in order if len(proof[z])==3];lemmas=[c for c in lemmas if len(c)<=2 or c in [(x,) for x in targets]]
    def derive(ls):
        db=base.copy();out=[];todo=ls.copy()
        while todo:
            pending=[]
            for cl in todo:
                why=explain(db,cl)
                if why is None:pending.append(cl);continue
                i=len(src)+len(out);out.append([list(cl),why,i]);db.append((i,cl))
            if len(pending)==len(todo):break
            todo=pending
        goal=[i for i,c in db if len(c)==1 and c[0] in targets];
        if len(goal)!=5:return None
        used=set(goal);keep=[]
        for row in reversed(out):
            if row[2] in used:keep.append(row);used.update(row[1])
        return keep[::-1]
    cert=derive(lemmas)
    if cert is None:cert=derive([tuple(sorted(z)) for z in order if len(proof[z])==3]);assert cert
    for cl in [r[0] for r in reversed(cert) if len(r[0])>1 or r[0][0] not in targets]:
        if cl not in [r[0] for r in cert]:continue
        alt=derive([tuple(r[0]) for r in cert if r[0]!=cl]);
        if alt:cert=alt
    print('Trimmed proof:',verify(cert,src,targets));FILE.with_name('no_left_trim_signs.json').write_text(json.dumps(cert,separators=(',',':'))+'\n')

if __name__=='__main__':
    if '--build' in sys.argv:build()
    print('Replay:',verify(json.loads(FILE.with_name('no_left_trim_signs.json').read_text()),*instance()))
