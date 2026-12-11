"""All-k certificates for small diagonal bases. No full later rows.

For a<=16 all realizations have at most six free nonroot vertices (Mantel's
bound gives at least 17 independent sets already on seven vertices). For
fixed (a,b)>0 form the polynomial at the highest possible degree. Test its
integer zeros exactly: once its forward differences all have the eventual
sign no more zeros are possible. At exceptions test other degrees separately.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb, factorial, prod

from ramsey_cover_union_mobius import shapes, independent_masks
from ramsey_native_finish import orbit_size
from ramsey_cover_support_prediction import counts_after_deletion
from ramsey_root_cover_power_basis import load_bases


def data():
    ws=defaultdict(Counter);birth={}
    for f in range(7):
        for F in shapes(f):
            sets=independent_masks(F);a=len(sets)
            if a>16:continue
            h=counts_after_deletion(F);w=orbit_size(F)
            for P in sets:
                p=P.bit_count();key=a,h[P];birth.setdefault(key,f+1)
                ws[key][f-p,p]+=Fraction(w,comb(f,p))
    return ws,birth


def zeros(coefs,t0):
    # coefs are the forward differences at zero in the Newton/binomial basis.
    v=coefs.copy();direction=1 if v[-1]>0 else -1;t=0
    while not (v[0]*direction>0 and all(x*direction>=0 for x in v)):
        if t>=t0 and v[0]==0:yield t
        for j in range(len(v)-1):v[j]+=v[j+1]
        t+=1


@lru_cache(None)
def layer(c,a,b):
    """Degree n-c. Sum first on the c nonneighbors, then on free neighbors.
    Return integer kernel indexed by (i(B),p), not depending on n.
    """
    coeff=Counter()
    for B in shapes(c):
        sets=independent_masks(B);q=len(sets);w=orbit_size(B)
        for kept in range(1<<c):
            free=[s for s in sets if s&kept==s]
            if len(free)!=b:continue
            sign=(-1)**(c-kept.bit_count())
            for p in range(a.bit_length()):
                for neis in combinations_with_replacement(sets,p):
                    count=sum(1<<sum(not N&s for N in neis) for s in free)
                    if count==a:
                        mult=factorial(p)//prod(factorial(h) for h in Counter(neis).values())
                        coeff[q,p]+=w*sign*mult
    return coeff


def signed_at(k,c,a,b):
    n=k-1;t=n-c
    return comb(n,c)*sum((-1)**(t-p)*v*comb(t,p)*q**(t-p)
                          for (q,p),v in layer(c,a,b).items() if p<=t)


def zero_base_check(ws,birth,a):
    # At the extreme degree the zero-base coefficient is the negative sum
    # of the positive-base coefficients with the same a and minimal ell.
    first=min(k for (aa,b),k in birth.items() if aa==a)
    ell=min(c for (aa,b),w in ws.items() if aa==a for c,p in w)
    weights={(b,p):int(v) for (aa,b),w in ws.items() if aa==a
             for (c,p),v in w.items() if c==ell}
    qs=[q for q in sorted({b for b,p in weights})
        for _ in range(max(p for b,p in weights if b==q)+1)]
    # Up to a common nonzero signed factor, the sequence is a sum of q^t
    # times polynomials. (E-q) applied deg+1 times kills each q block.
    vals=[sum((-1)**p*v*comb(t,p)*b**(t-p) for (b,p),v in weights.items() if p<=t)
          for t in range(len(qs))]
    chain=[]
    for q in qs:
        chain.append(vals[0]);vals=[y-q*x for x,y in zip(vals,vals[1:])]
    assert chain[-1] and first>=ell+1
    t=0
    while not (chain[0]*chain[-1]>0 and all(v*chain[-1]>=0 for v in chain)):
        assert t+ell+1<first or chain[0]!=0,(a,t)
        chain=[q*x+y for q,x,y in zip(qs,chain,chain[1:]+[0])];t+=1
    # Each next value is q times itself plus the following chain entry.
    # Thus the sign and nonvanishing of the first entry persist forever.


def main():
    ws,birth=data();ref=load_bases();exceptional=[];large=[]
    for (a,b),w in sorted(ws.items()):
        ell=min(c for c,p in w);pmax=max(p for c,p in w if c==ell)
        coeff=[int(w[ell,p])*(-1)**p*b**(pmax-p) for p in range(pmax+1)]
        assert all(x.denominator==1 for x in w.values())
        for k in range(birth[a,b],8):
            t=k-1-ell
            if t<0:continue
            q=sum(v*comb(t,p) for p,v in enumerate(coeff) if t>=p)
            assert Fraction(comb(k-1,ell)*(-1)**t*b**t*q,b**pmax)==ref[k].inside.get((0,a,b,t),0)
        # Also handle any row before the minimum-ell realization first fits.
        candidates=list(range(birth[a,b],ell+1))
        candidates += [ell+t+1 for t in zeros(coeff,max(0,birth[a,b]-1-ell))]
        for k in candidates:
            if k in ref:
                assert any(j==0 and (aa,bb)==(a,b) for j,aa,bb,e in ref[k].inside)
            else:
                for c in range(ell+1,min(k,7)):
                    value=signed_at(k,c,a,b)
                    if value:break
                else:raise AssertionError(('unresolved',a,b,k))
                for small,basis in ref.items():
                    if small>c:
                        assert signed_at(small,c,a,b)==basis.inside.get((0,a,b,small-1-c),0)
                large.append((a,b,k,k-1-c,value))
            exceptional.append((a,b,k))
    # Test the adjacent degree itself, not just the existence of a survivor.
    for a,b,k in exceptional:
        ell=min(c for c,p in ws[a,b]);assert k>=ell+2
        assert signed_at(k,ell+1,a,b)!=0,(a,b,k)
    # q-groups at the only two exceptions in the infinite (4*2^s,4) family.
    for a,expected in [(8,{5:480,6:1080,8:480}),(16,{5:-120,6:-240,8:-120})]:
        grouped=Counter()
        for (q,p),v in layer(3,a,4).items():
            if p<=2:grouped[q]+=10*(-1)**(2-p)*comb(2,p)*q**(2-p)*v
        assert grouped==expected
    first_bases={a for a,b in ws}
    for a in first_bases:zero_base_check(ws,birth,a)
    print(f'{len(ws)} positive-second-base pairs and {len(first_bases)} zero-second-base pairs; '
          f'{len(exceptional)} exceptional (pair,k) cases; all resolved.')
    print('Exceptions beyond cached rows (a,b,k,e,coefficient):',large)


if __name__=='__main__':main()
