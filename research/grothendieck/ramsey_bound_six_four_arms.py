"""Exact degree-four contribution at order 22. Target catalogue is an after-check only."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import comb,factorial
from pathlib import Path
import argparse,json
from ramsey_bound_five_count import decode
from ramsey_child_centered_layer import canon
from ramsey_first_nonzero_boundary import canonical,edges,induced,labels
from ramsey_gain_antichain import independent


def bits(m):
    while m:
        x=m&-m;yield x.bit_length()-1;m^=x


def finish(g):
    I=sorted(independent(g));n=len(g);sz=len(I);T={k:[x for x in I if x.bit_count()==k] for k in (3,4,5)}
    assert max(map(int.bit_count,I))==5 and n==17
    # miss[k][i] indexes all named independent k-sets missed by support I[i].
    miss={k:[sum(1<<h for h,x in enumerate(xs) if not s&x) for s in I] for k,xs in T.items()}
    assert all(miss[5]) # otherwise a repeated support would need a separate diagonal term
    allrows=(1<<sz)-1
    # H[k][h] flags supports that HIT the h-th k-set; meet residual tests by intersection.
    H={k:[sum(1<<i for i,s in enumerate(I) if s&x) for x in T[k]] for k in (3,4)}
    @lru_cache(None)
    def hit(k,mask):
        row=allrows
        for h in bits(mask):
            row&=H[k][h]
            if not row:break
        return row
    N=[sum(1<<j for j in range(i+1,sz) if not (miss[5][i]&miss[5][j])) for i in range(sz)]
    @lru_cache(None)
    def four_gate(i,j):return hit(4,miss[4][i]&miss[4][j])
    pairs=sum(x.bit_count() for x in N);tri=cliques=after4=0;out=[]
    for i,nb in enumerate(N):
        for j in bits(nb):
            nxt=nb&N[j]
            if not nxt:continue
            tri+=nxt.bit_count()
            for k in bits(nxt):
                last=nxt&N[k];cliques+=last.bit_count()
                if not last or not ((four_gate(i,j)>>k)&1):continue
                last &= four_gate(i,j)&four_gate(i,k)&four_gate(j,k);after4+=last.bit_count()
                if not last:continue
                last &= hit(3,miss[3][i]&miss[3][j]&miss[3][k]);out.extend([I[i],I[j],I[k],I[h]] for h in bits(last))
    hit.cache_clear();four_gate.cache_clear()
    return dict(edges=edges(g),supports=sz,five_sets=len(T[5]),compatible_pairs=pairs,pair_triangles=tri,pair_cliques=cliques,after_four_tests=after4,unordered=len(out),named=24*len(out),arms=out)


def make(g,arms):
    n=len(g);v=n+4;h=tuple(row|sum(((s>>i)&1)<<(n+j) for j,s in enumerate(arms)) for i,row in enumerate(g));return h+tuple(s|1<<v for s in arms)+(((1<<4)-1)<<n,)


def frame_check(row):
    g=row['masks'];tau=list(range(17))
    for i,j in ((1,3),(2,4),(5,7),(6,8),(9,10),(11,12),(13,14),(15,16)):tau[i],tau[j]=j,i
    def perm(s):return sum(1<<tau[i] for i in bits(s))
    assert row['aut']==2 and all(perm(r)==g[tau[i]] for i,r in enumerate(g))
    triple=(8746,17560,69908);base=2118
    possible={s for s in independent(tuple(g)) if base&s==base};assert possible=={base,base|1,base|1<<15}
    arms={tuple(sorted((*triple,s))) for s in possible};arms|={tuple(sorted(map(perm,x))) for x in arms}
    assert len(arms)==6 and arms==set(map(tuple,row['arms']))


def check(root,source=None,export=False):
    dest=root/'ramsey_bound_six_four_arms.json';prior=json.loads(dest.read_text()) if dest.exists() else None
    if source is None:gs={tuple(row['masks']) for row in prior['cores'].values()}
    else:gs={canonical(decode(l.split()[1])) for l in source.read_text().splitlines()}
    assert len(gs)==7 and sum(map(labels,gs))==json.loads((root/'ramsey_bound_five_counts.json').read_text())['17']['labeled_fillings']
    rows={};produced=set();loc={};canon_cache={}
    for i,g in enumerate(sorted(gs,key=lambda x:(edges(x),x)),1):
        tag=f'B{i}';loc[g]=tag;row=finish(g);row['masks']=list(g);row['aut']=factorial(17)//labels(g);rows[tag]=row
        for arms in row['arms']:
            child=make(g,arms);assert all(not (child[i]&child[j]) for i,j in combinations(range(22),2) if child[i]>>j&1);assert max(map(int.bit_count,independent(child)))==6
            ch=canonical(child);produced.add(ch);canon_cache.setdefault(ch,Counter())[tag]+=1
        print(tag,*(row[k] for k in ('edges','supports','compatible_pairs','pair_triangles','pair_cliques','after_four_tests','unordered','named')),flush=True)
    frame_check(rows['B2'])
    # Pre-catalogue predictions: fixed root and one prescribed neighbor set, then any degree-four root start.
    F=sum(labels(tuple(v['masks']))*v['named'] for v in rows.values());fixedroot=comb(21,4)*F
    print('predicted fixed-start',F,'fixed-root degree-four',fixedroot,'child shapes',len(produced),flush=True)
    # Compare with deletion of each degree-four root in the independent 22 catalogue.
    catpath=root.parent/'chatgpt/ramsey/pauli-realization-catalogues/r37_22.g6';lines=catpath.read_text().splitlines();assert len(lines)==191
    ref={k:Fraction() for k in rows};seen=set();mass=Fraction();root_hist=Counter()
    for line in lines:
        child=decode(line);roots=[i for i,x in enumerate(child) if x.bit_count()==4];root_hist[len(roots)]+=1
        if not roots:continue
        c=canonical(child);seen.add(c);ac=canon(c)[1];tally=Counter()
        for v in roots:
            vs=[i for i in range(22) if i!=v and not (child[v]>>i&1)];tally[loc[canonical(induced(child,vs))]]+=1
        expect={tag:Fraction(r*row['aut'],ac) for tag,row in rows.items() if (r:=tally[tag])};assert expect==dict(canon_cache[c]);mass+=Fraction(factorial(21)*len(roots),ac)
        for tag,z in expect.items():ref[tag]+=24*z
    assert produced==seen and mass==fixedroot and all(ref[tag]==v['named'] for tag,v in rows.items());print('catalogue per core/child passed. Roots per shape',dict(sorted(root_hist.items())),flush=True)
    packet={'cores':rows,'fixed_start':F,'fixed_root_degree_four':fixedroot,'child_shapes':len(produced),'degree_four_roots_catalogue_histogram':{str(k):v for k,v in sorted(root_hist.items())}}
    if export:dest.write_text(json.dumps(packet,indent=2)+'\n')
    else:assert packet==prior

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--generated-exteriors',type=Path);p.add_argument('--export',action='store_true');a=p.parse_args();check(Path(__file__).parent,a.generated_exteriors,a.export)
