"""All-order cover-strip EGF: sparse terms z^p/p! exp(b*z), before cover label choice."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,permutations
from math import comb,factorial
from pathlib import Path
import json
from ramsey_gain_antichain import independent


def shapes(k):
    pairs=list(combinations(range(k),2));seen=set()
    for m in range(1<<len(pairs)):
        if m in seen:continue
        E=[e for i,e in enumerate(pairs) if m>>i&1];H=[0]*k
        for i,j in E:H[i]|=1<<j;H[j]|=1<<i
        if any(H[i]&H[j] for i,j in E):continue
        orbit={sum(1<<pairs.index(tuple(sorted((p[i],p[j])))) for i,j in E) for p in permutations(range(k))};seen.update(orbit);yield H,len(orbit)


def egf(k):
    ans=Counter();marked=Counter()
    for H,labelings in shapes(k):
        types=independent(H)
        for U in range(1<<k):
            subsets=[V for V in range(1<<k) if V&U==V];proj=Counter(s&U for s in types);base=proj.pop(0);ls=list(proj.items());bits=[1<<i for i in range(k) if U>>i&1];tests=[t for t in types if t and t&U==t];inc=[[j for j,t in enumerate(tests) if t&s] for s,_ in ls];vs=[([j for j,t in enumerate(tests) if t&V==t],(-1)**((U^V).bit_count())) for V in subsets];need=[t.bit_count() for t in tests];raw=Counter();stay=Counter();chosen=[0]*len(ls);hit=[0]*len(tests);degrees={b:0 for b in bits}
            def visit(i,p,w):
                if i==len(ls):
                    # w = number of ordered exceptional assignments, including lifts to full types.
                    for js,sg in vs:
                        if all(hit[j]>=need[j] for j in js):
                            tight=[tests[j] for j in js if hit[j]==need[j]];mask=0
                            for t in tight:mask|=t
                            q=1+len(tight);raw[p,q]+=sg*w
                            stay[p,q]+=sg*w*(k+sum(v for (s,_),v in zip(ls,chosen) if s&mask))
                    return
                s,m=ls[i];bs=[b for b in bits if b&s];cap=k-max(degrees[b] for b in bs);v=w
                for j in range(cap+1):
                    chosen[i]=j;visit(i+1,p+j,v*comb(p+j,j))
                    if j<cap:
                        v*=m
                        for b in bs:degrees[b]+=1
                        for z in inc[i]:hit[z]+=1
                for b in bs:degrees[b]-=cap
                for z in inc[i]:hit[z]-=cap
            visit(0,0,1)
            for (p,q),w in raw.items():ans[base,p]+=F(w*labelings,q)
            for (p,q),w in stay.items():marked[base,p]+=F(w*labelings,q)
    return [{bp:w for bp,w in sorted(x.items()) if w} for x in (ans,marked)]


def total(k,terms,n):
    s=n-k
    if s<0:return 0
    return comb(n,k)*sum(w*comb(s,p)*b**(s-p) for (b,p),w in terms.items() if p<=s)


def main():
    from ramsey_first_cover import classes,ways
    from ramsey_reachable_word_basis import grade,aut
    data=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());out={}
    for k in (2,3,4):
        import csv
        terms,marked=egf(k);out[str(k)]={key:{f'{b},{p}':str(w) for (b,p),w in tt.items()} for key,tt in [('total',terms),('stay_times_n',marked)]}
        stored=Path(__file__).with_name('ramsey_cover_powers.csv');assert terms=={(int(r['base']),int(r['pinned'])):F(r['coefficient']) for r in csv.DictReader(stored.read_text().splitlines()) if r['weight']=='N' and int(r['cover'])==k}
        print(k,'terms',len(terms),'bases',sorted({b for b,p in terms}),'max degree',max(p for b,p in terms),flush=True)
        n={2:5,3:6,4:7}[k];assert total(k,terms,n)==sum(ways(o,parts) for _,_,o,parts,_ in classes(range(n),k))
        for n,tag in [(8,'parent'),(9,'child')]:
            ref=sum(factorial(n)//aut(tuple(g)) for g,a in zip(data[tag+'_adjacency'],data[tag+'_grade']) if n-a==k);assert total(k,terms,n)==ref
            from ramsey_reachable_word_basis import delete
            S=sum(factorial(n-1)*sum(grade(delete(tuple(g),i))==a for i in range(n))//aut(tuple(g)) for g,a in zip(data[tag+'_adjacency'],data[tag+'_grade']) if n-a==k);assert n*S==total(k,marked,n)
        S10=I10=0
        for g,a in zip(data['child_adjacency'],data['child_grade']):
            if 9-a not in (k,k-1):continue
            g=tuple(g);sets=independent(g);maxima=[s for s in sets if s.bit_count()==a];inc=sum(any(not s&t for t in maxima) for s in sets);mult=factorial(9)//aut(g)
            if 9-a==k:I10+=mult*inc
            else:S10+=mult*(len(sets)-inc)
        assert 10*S10==total(k,marked,10) and S10+I10==total(k,terms,10)
        tab=csv.DictReader(Path(__file__).with_name('ramsey_small_cover_table.csv').read_text().splitlines());assert total(k,terms,10)==sum(comb(9,int(r['degree']))*int((r['cover_coefficients']+';0;0;0;0').split(';')[k]) for r in tab if r['labels']=='10')
        print('n*S terms',len(marked),'n: (stay,increase)',[(n,total(k,marked,n)/n,total(k,terms,n)-total(k,marked,n)/n) for n in (8,9,10,11)],flush=True)
    path=Path(__file__).with_name('ramsey_strip_egf.json');import sys
    if '--export' in sys.argv:path.write_text(json.dumps(out,indent=2)+'\n')
    else:assert out==json.loads(path.read_text())

if __name__=='__main__':main()
