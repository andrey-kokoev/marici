"""One prospective parent-only motif test. Stop at the first match, including on failure."""
from ramsey_least_edit_fold import *

def motif(a):
    for u,v in combinations(range(27),2):
        if (a[u]>>v&1 or a[u].bit_count()!=7 or a[v].bit_count()!=7 or (a[u]&a[v]).bit_count()!=4):continue
        X=a[u]^a[v];priv=[j for j in range(27) if X>>j&1];
        if sorted((a[j]&X).bit_count() for j in priv)==[2,2,2,2,3,3]:return u,v

def run():
    T=D.parent;trained={x['record'] for x in json.loads((T/'ramsey_centered_family_envelope.json').read_text())['types']};
    for n in ('cross_leg_envelope','double_cross_paths'):trained|={r['record'] for r in json.loads((T/('ramsey_'+n+'.json')).read_text())['cases']}
    with gzip.open(CAT/'r38_27.g6.gz','rt') as f:
        for idx,line in enumerate(f):
            if idx in trained:continue
            a=decode(line.strip());uv=motif(a)
            if uv is not None:break
        else:raise RuntimeError('no holdout')
    u,v=uv;lg=lambda m:[j for j in range(27) if m>>j&1];priv=[lg(a[u]&~a[v]),lg(a[v]&~a[u])];print('selected',idx,uv,priv,flush=True);h=a[:];
    for j in priv[1]:h[j]^=1<<v;h[v]^=1<<j
    vs=[j for j in range(27) if j!=u];g=induced(h,vs);valid=check(g,(1<<26)-1,3,8);I=[0]
    for i,n in enumerate(g):I.extend([q|1<<i for q in I if not n&q]);
    bad=[[vs[j] for j in range(26) if q>>j&1] for q in I if q.bit_count()==8];assert valid==(not bad);m=sum(map(int.bit_count,a))//2;exact=search(a,m-7-76+4);wins=[s for s in exact['legal_outputs'] if s['delete'] in uv and len(s['add'])<=2 and all(tuple(sorted((keep,j))) in s['remove'] for keep,pr in zip(uv,priv) if keep!=s['delete'] for j in pr)];out=dict(record=idx,pair=uv,old_edges=m,shared=lg(a[u]&a[v]),private=priv,fold_legal=valid,blue_eights=bad,continued=len(wins),all_bounded=exact);print('fold',valid,'blue eights',bad[:1],'continued',len(wins));(T/'ramsey_domino_fold_test.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
