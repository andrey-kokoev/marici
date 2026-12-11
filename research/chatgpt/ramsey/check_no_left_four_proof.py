"""Build and replay a hand-checkable certificate with the four-site rule."""
from itertools import combinations
from pathlib import Path
import json,sys
from check_no_left_length_toggle import rows,name,pivot

FILE=Path(__file__).with_name('no_left_four_proof.json')

def run(build):
    _,ns,t,c=rows()[6];assert (5,10) in c
    obs={name(e):v for e,v in t.items() if v};edges=[name(e) for e in t if e!=pivot];sets={' '.join(map(str,q)):[name(e) for e in combinations(q,2) if e!=pivot] for q in combinations(ns,4)}
    targets={name((x,16)):s for x,s in ((5,2),(8,2),(9,1),(10,2),(11,1))}
    def refute(f,branch=False):
        initial=f
        f=f.copy();trace=[]
        while True:
            old=len(f)
            for q,es in sets.items():
                pos={f[e] for e in es if e in f};us=[e for e in es if e not in f]
                if len(pos)!=1 or len(us)>1:continue
                if not us:
                    needed=set(es);proof=[q]
                    for e,k in reversed(trace):
                        if e in needed:needed.update(sets[k]);proof.append(k)
                    return proof[::-1]
                e,=us;f[e]=3-pos.pop();trace.append((e,q))
            if len(f)==old:
                if not branch:return None
                score={}
                for es in sets.values():
                    if len({f[x] for x in es if x in f})!=1:continue
                    us=[x for x in es if x not in f]
                    for x in us:score[x]=score.get(x,0)+2**-len(us)
                x=max(score,key=score.get);return {'split':x,'cases':[refute({**initial,x:w},True) for w in (1,2)]}
    def leaves(p):return [p] if isinstance(p,list) else [a for b in p['cases'] for a in leaves(b)]
    if build:
        known=obs.copy();out=[]
        while not targets.items()<=known.items():
            opts=[]
            for e in edges:
                if e in known:continue
                for v in (1,2):
                    p=refute({**known,e:3-v})
                    if p:opts.append((len(p),e,v,p))
            if not opts:
                for e,v in targets.items():
                    if e in known:continue
                    f={**known,e:3-v}
                    for x in edges:
                        if x in f:continue
                        a=refute({**f,x:1});b=a and refute({**f,x:2})
                        if b:opts.append((len(a)+len(b),e,v,{'split':x,'cases':[a,b]}));break
                if not opts:
                    e,v=next((e,v) for e,v in targets.items() if e not in known);opts.append((0,e,v,refute({**known,e:3-v},True)))
            _,e,v,p=min(opts,key=lambda o:o[:3]);known[e]=v;out.append([e,v,p])
        # Drop intermediate lemmas not used by any target proof.
        needed=set(targets);keep=[]
        for e,v,p in reversed(out):
            if e in needed:
                keep.append([e,v,p]);paths=leaves(p);needed.update(x for path in paths for q in path for x in sets[q])
        FILE.write_text(json.dumps(keep[::-1],indent=1)+'\n')
    known=obs.copy();proof=json.loads(FILE.read_text())
    for e,v,path in proof:
        assert e not in known and e in edges and v in (1,2);f={**known,e:3-v}
        def replay(f,path):
          if isinstance(path,dict):
            x=path['split'];assert x in edges and x not in f and len(path['cases'])==2
            for w,b in enumerate(path['cases'],1):replay({**f,x:w},b)
            return
          for i,q in enumerate(path):
            es=sets[q];missing=[x for x in es if x not in f];s={f[x] for x in es if x in f};assert len(s)==1
            if i==len(path)-1:assert not missing
            else:x,=missing;f[x]=3-s.pop()
        if isinstance(path,dict):
            x=path['split'];assert x in edges and x not in f and len(path['cases'])==2
            for w,branch in enumerate(path['cases'],1):replay({**f,x:w},branch)
        else:replay(f,path)
        known[e]=v
    length=lambda p:sum(map(len,leaves(p)))
    assert targets.items()<=known.items();print(len(proof),'lemmas;',sum(length(p) for _,_,p in proof),'four-site checks;',[(e,v,length(p)) for e,v,p in proof])

if __name__=='__main__':run('--build' in sys.argv)
