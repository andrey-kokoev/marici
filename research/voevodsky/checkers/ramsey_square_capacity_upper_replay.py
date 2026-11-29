"""Dual search: choose arbitrary 5-bit rows per exterior vertex (not maximal red neighborhoods per port). Reject a branch by direct clique test as soon as a site is inserted."""
from ramsey_path_square_four_port import CAT,T,decode,json,combinations
from ramsey_retention_slice import has

def run():
    cap=json.loads((T/'ramsey_square_exterior_capacity.json').read_text());local=json.loads((T/'ramsey_square_exterior_interface.json').read_text());sel=cap['selection'];p=sel['path'];g=decode((CAT/sel['catalogue']).read_text().splitlines()[sel['record']]);base=g[:]+[0]*5;mask=lambda v:sum(1<<i for i in v);P=mask(p+list(range(22,27)));S=cap['viable'];blocks=[tuple(t['sites']) for t in cap['minimal_infeasible']];proofs=[]
    for j,r in local['ports'].items():
        u=int(j);base[u]=mask(p[i-1] for i in r)
        for i in r:base[p[i-1]]|=1<<u
    def trials(sites):
        tries=0
        def rec(h,A,n):
            nonlocal tries
            if n==len(sites):return True
            x=sites[n];assert x<22
            for t in range(32):
                tries+=1;neigh=(g[x]&A)|(t<<22);b=h[:];b[x]=neigh
                for i in range(len(b)):
                    if neigh>>i&1:b[i]|=1<<x
                if has(b,neigh,2) or has([~v for v in b],A&~neigh,6):continue
                if rec(b,A|1<<x,n+1):return True
            return False
        return rec(base,P,0),tries
    for block in blocks:
        ok,n=trials(block);assert not ok;proofs.append(dict(sites=block,trials=n))
    surviving=[s for s in combinations(S,7) if not any(len(b)==2 and set(b)<=set(s) for b in blocks)];elim=[(s,next(b for b in blocks if set(b)<=set(s))) for s in surviving];assert len(elim)==6;out=dict(block_replay=proofs,all_sevens=len(list(combinations(S,7))),after_pair_tests=elim);(T/'ramsey_square_capacity_upper_replay.json').write_text(json.dumps(out,indent=1)+'\n');print(out)
if __name__=='__main__':run()
