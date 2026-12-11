"""Find the candidate maximum source windows IN an unlabelled [4,5]
endpoint. Do not generate either forward route. Regularity plus forbidden
cliques is a necessary filter; count every induced window satisfying it."""
from itertools import combinations as K

def windows(g,n,degree,forbid,b):
    adj=[sum(1<<j for j in r) for r in g];N=len(g);full=(1<<N)-1
    # Add vertices in increasing order. Test only a newly closed clique.
    def scan(sel,pool,chosen):
        if len(chosen)==n:
            if all((sel&adj[j]).bit_count()==degree for j in chosen):yield frozenset(chosen)
            return
        while pool.bit_count()>=n-len(chosen):
            bit=pool&-pool;pool^=bit;i=bit.bit_length()-1;s=sel|bit
            if (adj[i]&s).bit_count()>degree or (adj[i]&(s|pool)).bit_count()<degree:continue
            if any((adj[j]&s).bit_count()>degree or (adj[j]&(s|pool)).bit_count()<degree for j in chosen):continue
            nb=sel&(adj[i] if b else ~adj[i]);ids=[j for j in chosen if nb>>j&1]
            if any(all((v in g[u])==b for u,v in K(t,2)) for t in K(ids,forbid-1)):continue
            yield from scan(s,pool,chosen+[i])
    yield from scan(0,full,[])

def square_seeds(g,W):
    for a in K(sorted(W),8):
        A=set(a);C={i for i in A if len(g[i]&A)==3};U=A-C
        if len(C)!=4 or any(len(g[i]&C)!=2 or len(g[i]&U)!=1 for i in C) or any(len(g[i]&C)!=1 or len(g[i]&U)!=1 for i in U):continue
        spoke={i:next(iter(g[i]&U)) for i in C}
        if any((spoke[j] in g[spoke[i]])==(j in g[i]) for i,j in K(C,2)):continue
        for c in C:
            s=C-{c};ends=s&g[c];yield A,s|{spoke[i] for i in ends},[(i,spoke[i]) for i in ends]

def read_entry(g,W,via):
    from check_flag_square_entry import entry_row
    order=sorted(W);h=[{j for j,u in enumerate(order) if u in g[t]} for t in order];idx={u:i for i,u in enumerate(order)}
    for A,S,edges in square_seeds(g,W):
        try:r,_=entry_row(h,{idx[i] for i in S},{idx[i] for i in A},via)
        except ValueError:continue
        hit={order[i] for i in r}
        for p in set(range(len(g)))-W:
            if hit==g[p]&W:yield A,S,edges,p

def read_boundary(g,W,A,p):
    from check_source_boundary_write import source_step
    order=sorted(W)+[p];idx={u:i for i,u in enumerate(order)};h=[{idx[u] for u in g[t]&idx.keys()} for t in order]
    try:out=source_step(h,earlier={idx[u] for u in A})
    except (ValueError,AssertionError):return
    def align(prefix):
        i=len(prefix)
        if i==len(out):yield tuple(prefix[len(order):]);return
        for u in set(range(len(g)))-set(prefix):
            if all((prefix[j] in g[u])==(j in out[i]) for j in range(i)):yield from align(prefix+[u])
    yield from align(order)

def source_orientations(g,W,A,S,ed):
    from check_square_source_growth import shared_square,spoke_layer,complementing_turn
    order=sorted(S);h=[{j for j,u in enumerate(order) if u in g[t]} for t in order]
    for i,j in ed:
        eight,c,u=shared_square(h,(order.index(i),order.index(j)));src=spoke_layer(eight,c,u) if len(W)==13 else complementing_turn(eight,c,u)[0]
        def walk(prefix):
            k=len(prefix)
            if k==len(src):yield tuple(prefix);return
            for v in (A if k<8 else W)-set(prefix):
                if all((prefix[j] in g[v])==(j in src[k]) for j in range(k)):yield from walk(prefix+[v])
        for binding in walk(order):yield (i,j),binding

def verify_finish(g,order):
    from check_pivot_reservation_write import write_batch
    from itertools import permutations
    h=[{j for j,u in enumerate(order) if u in g[t]} for t in order];_,m,_=write_batch(h)
    for suffix in permutations(set(range(len(g)))-set(order)):
        f=order+tuple(suffix)
        if all((f[j] in g[f[i]])==b for (i,j),b in m.items()):yield f

def prepare_back(g,order):
    from check_pivot_preparation import marks,prepare
    idx={v:i for i,v in enumerate(order)};h=[{idx[u] for u in g[t]&idx.keys()} for t in order]
    if not list(marks(h)):yield tuple(order);return
    try:_,row,_=prepare(h)
    except (ValueError,AssertionError):return
    hit={order[i] for i in row}
    for v in set(range(len(g)))-idx.keys():
        if g[v]&idx.keys()==hit:yield from prepare_back(g,[*order,v])

if __name__=='__main__':
    from check_unmarked_endpoint_return import model
    from random import Random
    for via in [(3,5),(4,4)]:
        h,_=model(via);perm=list(range(24));Random(173).shuffle(perm);g=[set() for _ in perm]
        for i,ns in enumerate(h):g[perm[i]]={perm[j] for j in ns}
        for spec in [(13,4,3,True),(17,8,4,False)]:
            found=list(windows(g,*spec));print(via,spec[:2],len(found),flush=True)
            for W in found:
                trails=list(read_entry(g,W,(3,5) if spec[0]==13 else (4,4)));passed=[(A,S,ed,p,added) for A,S,ed,p in trails for added in read_boundary(g,W,A,p)];print('entry candidates',len(trails),'passing boundary',len(passed),flush=True)
                for A,S,ed,p,added in passed:
                    oriented=list(source_orientations(g,W,A,S,ed));replays=[f for edge,binding in oriented for t in prepare_back(g,[*binding,p,*added]) for f in verify_finish(g,t)];print('whole finish matches',len(replays));assert len(replays)==1 and len(oriented)==1 and oriented[0][0]==(perm[0],perm[1]);print('source sign test',[(perm.index(i),perm.index(j)) for (i,j),_ in oriented]);print('inferred end of preparation',[len(last) for last in prepare_back(g,[*sorted(W),p,*added])]);print('matches hidden test labels?',S==set(perm[:5]),A==set(perm[:8]),W==set(perm[:spec[0]]),p==perm[spec[0]],'seed edge choices',[(perm.index(i),perm.index(j)) for i,j in ed],flush=True)
