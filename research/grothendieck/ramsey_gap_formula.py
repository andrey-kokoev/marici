"""Collect positive gap terms, evaluate large gaps by binary powering, and audit.
Run with the path to the compiled skeleton enumerator.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
import json,subprocess,sys
from ramsey_gain_antichain import independent
from ramsey_reachable_word_basis import aut,code,delete,grade,order_counts_cached

@lru_cache(None)
def gap(g,ds):
    # h_{g-p}(ds), p strict I steps. Evaluate the denominator recurrence
    # at a distant index by x^index modulo its characteristic polynomial.
    l=len(ds);m=g-l+1
    if m<0:return 0
    if m==0:return 1
    h=[1]+[0]*(l-1);poly=[1]
    for d in ds:
        for j in range(1,l):h[j]+=d*h[j-1]
        poly=[a-b*d for a,b in zip([0]+poly,poly+[0])]
    if m<l:return h[m]
    def mul(a,b):
        r=[0]*(2*l-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):r[i+j]+=x*y
        for i in reversed(range(l,len(r))):
            for j in range(l):r[i-l+j]-=r[i]*poly[j]
        return r[:l]
    a=[1]+[0]*(l-1);b=[0,1]+[0]*(l-2) if l>1 else [ds[0]]
    while m:
        if m&1:a=mul(a,b)
        m//=2
        if m:b=mul(b,b)
    return sum(x*y for x,y in zip(a,h))


def pure(g):
    I=independent(g);a=max(map(int.bit_count,I));union={}
    for m in I:
        if m.bit_count()!=a:continue
        delta=Counter({m:1})
        for x,w in union.items():delta[m|x]-=w
        union.update((x,union.get(x,0)+w) for x,w in delta.items());union={x:w for x,w in union.items() if w}
    out=Counter()
    for x,w in union.items():out[sum(not s&x for s in I)]+=w
    return out


def parse(text):
    terms=[]
    for line in text.splitlines():
        w,*parts=line.split();ds=tuple(tuple(map(int,x.split(','))) for x in parts);assert all(x==tuple(sorted(x)) for x in ds);terms.append((int(w),ds))
    return terms


def evalword(terms,gs):
    z=0
    for w,ds in terms:
        for g,r in zip(gs,ds):
            if len(r)>g+1:break
            w*=gap(g,r)
        else:z+=w
    return z


def verify(exe):
    root=Path(__file__).parent;db=json.loads((root/'ramsey_shape_layer_8_9.json').read_text());tables=json.loads((root/'ramsey_strip_egf.json').read_text())
    def coeff(k,n,tag):
        s=n-k;return comb(n,k)*sum(Fraction(w)*comb(s,p)*b**(s-p) for bp,w in tables[str(k)][tag].items() for b,p in [map(int,bp.split(','))] if p<=s)
    for k,l in [(2,8),(4,9)]:
        text=subprocess.check_output([exe,str(k),str(l)],text=True);terms=parse(text)
        if k==2:
            assert text==(root/'ramsey_two_stay_gap_terms.txt').read_text()
            # Univariate diagonal: substitute z in every gap and multiply by z^k.
            # Each term has at most l+1 denominator factors. Compare its rational
            # sequence to the separate strip formula through a provably sufficient cut.
            rates={d for _,ds in terms for r in ds for d in r};maxpow={d:max(sum(r.count(d) for r in ds) for _,ds in terms) for d in rates}
            # n^k from the cover-label choice times a degree-p binomial needs k+p+1 poles.
            for bp in tables['2']['total']:
                b,p=map(int,bp.split(','));maxpow[b]=max(maxpow.get(b,0),k+p+1)
            cut=sum(maxpow.values())+k+1
            for n in range(k,cut+1):
                z=sum(w*gap(n,tuple(d for r in ds for d in r)) for w,ds in terms);assert z==coeff(k,n,'total')
        print(k,'skeleton lists',len(terms),'strict-length frequencies',sorted(Counter(sum(map(len,ds))-1 for w,ds in terms).items()),flush=True)
        for n,tag in [(8,'parent'),(9,'child')]:
            ref=Counter();tail=Counter();prefix='I'*4+'S'*4
            for g,a in zip(db[tag+'_adjacency'],db[tag+'_grade']):
                if n-a!=k:continue
                g=tuple(g);counts=order_counts_cached(g);d=aut(g)
                for u,w in counts.items():ref[u]+=w//d
                if k==4 and n==8 and prefix in counts:
                    for b,w in pure(g).items():tail[b]+=counts[prefix]//d*w
            totals=stay=0
            for pos in combinations(range(n),k):
                u=''.join('S' if i in pos else 'I' for i in range(n));v=evalword(terms,tuple(map(len,u.split('S'))));assert v==ref[u],(u,v,ref[u]);totals+=v;stay+=v*u.endswith('S')
            assert totals==coeff(k,n,'total') and n*stay==coeff(k,n,'stay_times_n');print(n,len(ref),'histories',totals,flush=True)
            if tail:
                tail={b:w for b,w in sorted(tail.items()) if w};assert sum(tail.values())==ref[prefix];print('I^4 S^4 I^g:',tail,flush=True)
                assert sum(w*b for b,w in tail.items())==evalword(terms,(4,0,0,0,1))
                # At g=2 compare against direct nine-label prefix followed by one legal support.
                direct=0
                for g,a in zip(db['child_adjacency'],db['child_grade']):
                    if a!=5:continue
                    g=tuple(g);z=order_counts_cached(g).get(prefix+'I',0)//aut(g);I=independent(g);M=[m for m in I if m.bit_count()==a];direct+=z*sum(any(not s&m for m in M) for s in I)
                assert sum(w*b*b for b,w in tail.items())==direct

def tail_table(export=False):
    root=Path(__file__).parent;db=json.loads((root/'ramsey_shape_layer_8_9.json').read_text())
    G={8:list(map(tuple,db['parent_adjacency'])),9:list(map(tuple,db['child_adjacency']))};G[7]=sorted({code(delete(g,i)) for g in G[8] for i in range(8)})
    out={};allwords={}
    for n,gs in sorted(G.items()):
        for g in gs:
            if grade(g)!=n-4:continue
            d=aut(g);profile=pure(g)
            for u,x in order_counts_cached(g).items():
                w,r=divmod(x,d);assert not r;allwords[u]=allwords.get(u,0)+w
                if u.endswith('S'):
                    sums=out.setdefault(u,Counter())
                    for b,v in profile.items():sums[b]+=w*v
    for u,t in out.items():
        for n in range(len(u),10):assert sum(w*b**(n-len(u)) for b,w in t.items())==allwords.get(u+'I'*(n-len(u)),0)
    # Every 9->10 first-tail term also agrees with independently counted legal supports.
    ref=Counter()
    for g in G[9]:
        if grade(g)!=5:continue
        I=independent(g);M=[m for m in I if m.bit_count()==5];inc=sum(any(not s&m for m in M) for s in I)
        for u,w in order_counts_cached(g).items():ref[u+'I']+=w//aut(g)*inc
    for u,t in out.items():assert sum(w*b**(10-len(u)) for b,w in t.items())==ref[u+'I'*(10-len(u))]
    obj={u:{str(b):w for b,w in sorted(t.items()) if w} for u,t in sorted(out.items())};path=root/'ramsey_four_stay_gap_tails.json'
    if export:path.write_text(json.dumps(obj,indent=2)+'\n')
    else:assert obj==json.loads(path.read_text())
    print('complete unlimited final-gap profiles:',len(obj))

if __name__=='__main__':verify(sys.argv[1]);tail_table('--export' in sys.argv)
