"""Compare class-local necessity with necessity under a shared Q-star reader."""
from collections import defaultdict,Counter
from check_no_left_top_metric_tests import setup,BASE,EXTRA,name,FILE,json,combinations,pivot,Solver

def run():
    rs,fs=setup();rule=json.loads(FILE.read_text());db=defaultdict(list);occ=defaultdict(list);facts=[]
    for i,((ns,t),f) in enumerate(zip(rs,fs,strict=True)):
        p=''.join('+' if t[1,j]==1 else '-' for j in (10,11,14));tag=''.join(str(int(e in f)) for e in BASE+(EXTRA,));v=t.copy()
        for (x,j),b in t.items():
            if j==16 and not b:v[x,j]=1 if name((x,j)) in rule[tag] else 2
        facts.append(v);occ[p].extend((i,e) for e,b in v.items() if not b and e!=pivot)
        for q in combinations(ns,4):
            es=[e for e in combinations(q,2) if e!=pivot];
            for b in (1,2):
                if not any(v[e]==b for e in es):db[p].append((i,q,1 if b==1 else -1,[e for e in es if not v[e]]))
    for p in sorted(occ):
        es=sorted({e for _,e in occ[p]});ids={e:i for i,e in enumerate(es,1)};local={};both={};proof={}
        for cut in [*sorted({i for i,e in occ[p]}),None]:
            cls=[(i,q,[sg*ids[e] for e in missing]) for i,q,sg,missing in db[p] if cut is None or i==cut];wanted=es if cut is None else [e for i,e in occ[p] if i==cut]
            with Solver(name='g4',bootstrap_with=[c for _,_,c in cls]) as s:
                assert s.solve()
                for e in wanted:
                    signs=''.join(ch for sg,ch in ((1,'+'),(-1,'-')) if s.solve(assumptions=[sg*ids[e]]));assert signs
                    if cut is None:both[e]=signs
                    else:local[cut,e]=signs
                    if cut is not None and len(signs)==1:
                        for i,q,c in cls:
                            if c==[ids[e]*(1 if signs=='+' else -1)]:proof[cut,e]=q;break
        print(p,'shared',[(name(e),both[e]) for e in es]);print('occurrences',Counter((len(s),len(both[e])) for (i,e),s in local.items()),'direct proofs',len(proof));print('seed copies',[(i,name(e),s) for (i,e),s in local.items() if e[0]<5 and e[1]==15]);
        print('Forced only by sharing:',[(i,name(e),both[e]) for (i,e),s in local.items() if len(s)>len(both[e])]);
        if p=='+++':
            e=(1,15);i=1;cls=[(q,[sg*ids[h] for h in missing]) for cut,q,sg,missing in db[p] if cut==i];core=cls.copy()
            for row in cls:
                trial=core.copy();trial.remove(row)
                with Solver(name='g4',bootstrap_with=[c for _,c in trial]) as s:
                    if not s.solve(assumptions=[-ids[e]]):core=trial
            print('Generic Q/tP core:',[(q,[('+' if v>0 else '-')+name(es[abs(v)-1]) for v in c]) for q,c in core])
        if proof:
            (i,e),q=next(iter(proof.items()));print('Example',i,name(e),local[i,e],q,[(name(h),facts[i][h]) for h in combinations(q,2) if h!=e and h!=pivot]);

if __name__=='__main__':run()
