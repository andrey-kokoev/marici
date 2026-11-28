"""One preregistered counterfactual, no catalogue matching or endpoint scoring in source selection."""
from ramsey_least_edit_fold import *
from ramsey_cube_retention_floor import iso

def run():
    idx=374184
    with gzip.open(CAT/'r38_27.g6.gz','rt') as f:a=decode(next(islice(f,idx,None)).strip())
    u,v=2,5;N=lambda g,i:{j for j in range(27) if g[i]>>j&1};U=N(a,u);V=N(a,v);S=U^V;candidates=[];ct=Counter()
    for t in combinations(sorted(S),3):
        b=a[:];t=set(t)
        for i,group in [(u,t),(v,S-t)]:
            for j in S:
                if (j in group)!=bool(b[i]>>j&1):b[i]^=1<<j;b[j]^=1<<i
        ct['partitions']+=1
        if not check(b,(1<<27)-1,3,8):continue
        ct['legal']+=1
        if iso(b,a) is not None:continue
        ct['non_seed']+=1;candidates.append((len(t^(U-V)),sorted(t),b))
    out=dict(counts=ct,seed=idx);print(ct)
    if candidates:
        _,row,b=min(candidates);pred={(4,12),(6,24)};r=json.loads((D.parent/'ramsey_least_edit_fold.json').read_text());replays=[]
        for orig in r['legal_outputs']:
            z=orig['delete'];keep=v if z==u else u;rm=set(map(tuple,r['fold']['common_cuts']))|{tuple(sorted((keep,j))) for j in N(b,keep)-N(b,z)};vs=orig['core_labels'];h=b[:]
            for i,j in pred|rm:h[i]^=1<<j;h[j]^=1<<i
            g=induced(h,vs);rr=orig['rows'];end=g[:]+[s|(1<<34) for s in rr]+[255<<26]
            for j,s in enumerate(rr,26):
                for i in range(26):end[i]|=(s>>i&1)<<j
            assert check(end,(1<<35)-1,3,9);replays.append(dict(z=z,cuts=sorted(rm)))
        exact=search(b,14);w=exact['legal_outputs'];best=exact['minimum'];out.update(new_private_neighbors_of_2=row,source=b,replays=replays,search=exact,verdict=(best==14 and all(set(map(tuple,s['add']))==pred for s in w if s['cost']==best)));print('test input',row,'prediction',out['verdict'])
    (D.parent/'ramsey_private_split_prediction.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
