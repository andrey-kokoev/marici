"""Exact local extension rules: one old blue vertex must hit old blue sixes, two blue vertices must jointly hit old blue fives. Keep parent labels throughout."""
from ramsey_path_square_four_port import CAT,T,decode,graph,check,cliques,combinations,json
from collections import Counter

def run():
    sel=json.loads((T/'ramsey_path_square_selection.json').read_text());g=decode((CAT/sel['catalogue']).read_text().splitlines()[sel['record']]);p=sel['path'];off=sorted(set(range(len(g)))-set(p));sq=sorted([(1,5,8),(2,5,8),(1,4,8),(2,4,8)]);ss=[set(p[i-1] for i in r) for r in sq]+[{p[2]}];new=list(range(22,27));H={i:{j for j in p if g[i]>>j&1} for i in p};H.update(dict(zip(new,ss)))
    for j,row in zip(new,ss):
        for i in row:H[i].add(j)
    assert not any(check(H,1).values());fives=cliques(H,5,False);sixes=cliques(H,6,False);opts={};full={};singles=[];pairs=[];ct=Counter()
    def augmented(assign):
        h={i:set(s) for i,s in H.items()}
        for x,t in assign:
            h[x]=set(t)|{j for j in h if j<len(g) and g[x]>>j&1}
            for j in h[x]:h[j].add(x)
        return h
    for x in off:
        old={i for i in p if g[x]>>i&1};av={j for j,r in zip(new,ss) if not old&r};dem=[set(q) for q in sixes if not old.intersection(q)];ok=[];full[x]=old
        for m in range(32):
            s={j for i,j in enumerate(new) if m>>i&1};keep=s<=av and all(s&q for q in dem);assert keep==(not any(check(augmented([(x,s)]),1).values()));
            if keep:ok.append(s)
        opts[x]=ok;forced=set.intersection(*ok) if ok else set();single=dict(site=x,footprint=[i+1 for i,v in enumerate(p) if v in old],allowed=sorted(av),options=len(ok),forced=sorted(forced),no_contact_legal=set() in ok);singles.append(single)
        if ok:
            assert av in ok
            single['force_certificates']={u:sorted(next(q for q in dem if q&av=={u})) for u in forced}
        else:single['unhittable_six']=sorted(next(q for q in dem if not q&av))
    for x,y in combinations(off,2):
        red=bool(g[x]>>y&1);dem=[set(q) for q in fives if not (full[x]|full[y]).intersection(q)];good=[]
        for s in opts[x]:
            for t in opts[y]:
                if (not(s&t) if red else all((s|t)&q for q in dem)):good.append((s,t))
        kind='single_fails' if not opts[x] or not opts[y] else 'extendible' if good else 'joint_only_failure';ct[kind,'red' if red else 'blue']+=1;row=dict(pair=[x,y],red=red,status=kind,count=len(good));pairs.append(row)
        if good:assert not any(check(augmented([(x,good[0][0]),(y,good[0][1])]),1).values())
        if kind=='joint_only_failure':
            if red:assert all(s&t for s in opts[x] for t in opts[y]);row['conflicts']=[sorted(s&t) for s in opts[x] for t in opts[y]]
            else:
                mx=set.union(*opts[x],*opts[y]);row['unhittable_five']=sorted(next(q for q in dem if not q&mx))
    out=dict(selection=sel,ports=dict(zip(new,[*sq,[3]])),singles=singles,pairs=pairs,counts={'/'.join(k):v for k,v in ct.items()});(T/'ramsey_square_exterior_interface.json').write_text(json.dumps(out,indent=1)+'\n');print(out['ports'],[(r['site'],r['footprint'],r['options'],r['forced']) for r in singles],ct);print(next((r for r in pairs if r['status']=='joint_only_failure'),None));print(next((r for r in singles if not r['options']),None));print(next((r for r in singles if r['forced']),None))
if __name__=='__main__':run()
