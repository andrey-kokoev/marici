"""Reachability from the empty graph. Entries count labeled histories, not graphs
up to isomorphism. Compute ranks, relations and change-of-basis over Q.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,permutations
from math import factorial
from pathlib import Path
import argparse,json
from ramsey_child_centered_layer import canon,delete
from ramsey_gain_antichain import independent


@lru_cache(None)
def code(g):return canon(g)[0] if g else ()


@lru_cache(None)
def aut(g):return canon(g)[1] if g else 1


@lru_cache(None)
def grade(g):return max(map(int.bit_count,independent(g)))


def order_counts(g):
    """Group orders by their final vertex; pass only to its induced prefix."""
    if not g:return {'':1}
    out=Counter()
    for p,m in Counter(code(delete(g,v)) for v in range(len(g))).items():
        arrow='I' if grade(g)>grade(p) else 'S'
        for u,w in order_counts_cached(p).items():out[u+arrow]+=m*w
    assert sum(out.values())==factorial(len(g));return dict(out)

order_counts_cached=lru_cache(None)(order_counts)


def candidates(n,a):
    return sorted('I'+''.join('I' if j in pos else 'S' for j in range(1,n)) for pos in combinations(range(1,n),a-1))


def rows_for(gs):
    n=len(gs[0]);words=candidates(n,grade(gs[0]));rows={u:[] for u in words}
    for g in gs:
        cnt=order_counts_cached(g);d=aut(g)
        for u in words:
            x,r=divmod(cnt.get(u,0),d);assert not r;rows[u].append(x)
    return rows


def axpy(v,z,b):
    for j,w in b.items():
        x=v.get(j,0)+z*w
        if x:v[j]=x
        else:v.pop(j,None)


def reduce_rows(rows):
    piv={};coeff={};basis=[]
    for u,vals in rows.items():
        v={j:F(x) for j,x in enumerate(vals) if x};rel={}
        while v:
            i=min(v);z=v[i]
            if i not in piv:
                basis.append(u);piv[i]=({j:w/z for j,w in v.items()},{k:w/z for k,w in ({**{k:-x for k,x in rel.items()},u:1}).items()});coeff[u]={u:F(1)};break
            b,c=piv[i];axpy(v,-z,b);axpy(rel,z,c)
        else:coeff[u]=rel
    # Independent identity check on every column, not just pivot columns.
    for u,c in coeff.items():
        if u not in basis:assert all(x==sum(z*rows[v][i] for v,z in c.items()) for i,x in enumerate(rows[u]))
    return basis,coeff


def main(export=None):
    data=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());blocks={};indices={}
    for n,a in ((8,4),(9,4),(9,5)):
        tag='parent' if n==8 else 'child';gs=data[tag+'_adjacency'];ids=[i for i,b in enumerate(data[tag+'_grade']) if a==b];indices[n,a]=ids
        rows=rows_for([tuple(gs[i]) for i in ids]);basis,c=reduce_rows(rows);blocks[n,a]=rows,basis,c
        print(n,a,'shape/candidate/nonzero/rank',len(ids),len(rows),sum(any(v) for v in rows.values()),len(basis),flush=True)
        print('sample relations',[(u,{k:str(x) for k,x in b.items()}) for u,b in c.items() if b and u not in basis][:3],flush=True)
    certificate={}
    for (n,a),(rows,basis,c) in blocks.items():
        certificate[f'{n},{a}']={'basis':basis,'zero':[u for u,rel in c.items() if not rel],
            'nonzero_relations':{u:{v:str(z) for v,z in rel.items()} for u,rel in c.items() if rel and u not in basis}}
    # Locate the first source of the four nonzero dependencies. Check the two
    # nonunit relations one step earlier, on all seven-label grade-three shapes.
    seven=sorted({code(delete(tuple(g),v)) for g in data['parent_adjacency'] for v in range(8)})
    earlier=rows_for([g for g in seven if grade(g)==3]);b7,c7=reduce_rows(earlier)
    for u in ('ISIISSSI','ISISISSI'):
        assert blocks[8,4][2][u]=={v+'I':z for v,z in c7[u[:-1]].items()}
    # Independent two-order Gram check on named five-label fillings.
    from ramsey_closed_graded_layer import exhaustive,edges
    grades=exhaustive(5);gram=Counter();perms=list(permutations(range(5)))
    for h,a in grades.items():
        if a!=2:continue
        def word(p):
            old=0;u=''
            for j in range(1,6):
                z=max(k for k in range(j+1) if any(not h&edges(t) for t in combinations(p[:j],k)));u+='I' if z>old else 'S';old=z
            return u
        u=word(perms[0]);gram.update((u,word(p)) for p in perms)
    assert gram==Counter({(u,v):360 for u in ('IISSS','ISISS') for v in ('IISSS','ISISS')})
    five_cycle=tuple((1<<((i-1)%5))|(1<<((i+1)%5)) for i in range(5))
    assert order_counts_cached(five_cycle)=={'IISSS':60,'ISISS':60} and aut(five_cycle)==10
    for a,e in ((4,'S'),(5,'I')):
        old,b0,_=blocks[8,4];new,b1,c=blocks[9,a];idx={g:i for i,g in enumerate(indices[8,4])};idy={g:i for i,g in enumerate(indices[9,a])};K=[(idx[g],idy[h],w) for g,h,w in data['entries_parent_child_weight'] if g in idx and h in idy]
        for u in old:
            out=[0]*len(idy)
            for i,j,w in K:out[j]+=old[u][i]*w
            assert out==new[u+e]
        certificate['arrow '+e]={u:{v:str(z) for v,z in c[u+e].items()} for u in b0}
        print(e,'basis images direct',sum(u+e in b1 for u in b0),'out of',len(b0))
    if export:Path(export).write_text(json.dumps(certificate,indent=1),encoding='utf8')
    return blocks

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--export');args=parser.parse_args();main(args.export)
