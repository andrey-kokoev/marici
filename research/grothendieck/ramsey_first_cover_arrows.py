"""Split first-cover products before construction by newest label and its degree."""
from collections import Counter
from itertools import combinations
from math import factorial
from pathlib import Path
import json
from ramsey_first_cover import classes, ways, generate


def branches(C,H,out,parts,v):
    if v in C:
        i=C.index(v); degree=H[i].bit_count()+sum(c for _,s,c in parts if s>>i&1)
        yield 'S',degree,out,parts,frozenset();return
    rest=[x for x in out if x!=v]
    for j,(bound,s,c) in enumerate(parts):
        if v<=bound:continue
        rem=parts[:j]+([(bound,s,c-1)] if c>1 else [])+parts[j+1:]
        yield ('S' if bound>=0 else 'I'),s.bit_count(),rest,rem,frozenset(tuple(sorted((v,u))) for i,u in enumerate(C) if s>>i&1)


def sums(n,k,construct=False):
    v=n-1;counts=Counter();seen=set()
    for C,H,out,parts,_ in classes(range(n),k):
        w=ways(out,parts)
        if not w:continue
        total=0
        for e,d,rest,rem,extra in branches(C,H,out,parts,v):
            b=ways(rest,rem);counts[e,d]+=b;total+=b
            if construct and b:
                emitted=0
                for f in generate(C,H,rest,rem):
                    child=f|extra; parent=frozenset(p for p in child if v not in p)
                    support={i for i in range(v) if (i,v) in child};assert len(support)==d
                    assert not any(i in support and j in support for i,j in parent)
                    a=max(len(X) for j in range(n) for X in combinations(range(v),j) if not any(p in parent for p in combinations(X,2)))
                    assert e==('S' if a==n-k else 'I')
                    assert parent|{(i,v) for i in support}==child and child not in seen
                    seen.add(child);emitted+=1
                assert emitted==b
        assert total==w
    return +counts


def shape_reference(n,k):
    from ramsey_reachable_word_basis import aut,grade,delete
    data=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());tag={8:'parent',9:'child'}[n];out=Counter()
    for G,a in zip(data[tag+'_adjacency'],data[tag+'_grade']):
        if a!=n-k:continue
        g=tuple(G);bucket=Counter(('S' if grade(delete(g,i))==a else 'I',g[i].bit_count()) for i in range(n))
        for key,b in bucket.items():
            q,r=divmod(b*factorial(n-1),aut(g));assert not r;out[key]+=q
    return out

def forward_eight():
    from ramsey_reachable_word_basis import aut,code,grade,delete,independent
    data=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());out=Counter()
    parents={code(delete(tuple(g),i)) for g in data['parent_adjacency'] for i in range(8)}
    for g in parents:
        a=grade(g)
        if a not in (3,4):continue
        sets=independent(g);maxima=[s for s in sets if s.bit_count()==a];weight=factorial(7)//aut(g)
        for s in sets:
            inc=any(not s&t for t in maxima)
            if a+inc==4:out['I' if inc else 'S',s.bit_count()]+=weight
    return out

if __name__=='__main__':
    for n,k in [(6,3),(7,4),(8,4)]:
        z=sums(n,k,construct=n<=7)
        if n==8:assert z==shape_reference(n,k)==forward_eight()
        print(n,k,sorted(z.items()),'total',sum(z.values()),flush=True)
