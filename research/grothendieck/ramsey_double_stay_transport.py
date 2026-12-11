"""Two stays via transport of a containment index. Keys retain named subsets.
A[U][m] counts legal rows containing U, with joint miss signature m (by grade).
The last transport only needs A[0] and the disjoint-at-empty vector.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from ramsey_stay_mask_bridge import subsets, key
from ramsey_gain_mask_transport import readout
from ramsey_star_center_delta import families,PARENTS,independent,extend


def build(g,grades):
    I=independent(g);a=max(map(int.bit_count,I));W=[sorted(t for t in I if t.bit_count()==a-i) for i in range(grades)]
    A=defaultdict(Counter)
    for t in I:
        m=tuple(sum(1<<j for j,y in enumerate(w) if not t&y) for w in W)
        for u in subsets(t):A[u][m]+=1
    return A,list(map(len,W))


def signature(bin,widths):
    # The row equal to U attains all componentwise maxima in A[U].
    return tuple(max(m[i] for m in bin) for i in range(len(widths)))


def transport(A,widths,s,v,whole=True):
    selection=signature(A[s],widths);assert not selection[0]
    renames=[[1<<j for j in range(w) if r>>j&1] for r,w in zip(selection,widths)]
    @lru_cache(None)
    def lift(m):return tuple(m[i]|(sum(1<<j for j,b in enumerate(renames[i+1]) if b&m[i+1])<<widths[i]) for i in range(len(m)-1))
    B={}
    for u in A if whole else [0]:
        h=Counter();d=Counter()
        for m,n in A[u].items():h[lift(m)]+=n
        if not u&s:
            for b in subsets(s):
                for m,n in A.get(u|b,{}).items():d[m[:-1]]+=(-1)**b.bit_count()*n
        assert all(n>=0 for n in d.values());d=+d
        B[u]=h+d
        if whole and d:B[u|v]=d
    if not whole:return Counter({m[0]:w for m,w in B[0].items() if m[0]})
    return B,[widths[i]+len(renames[i+1]) for i in range(len(widths)-1)]


@lru_cache(None)
def canonical_table(items):
    # Canonicalize witness columns of a weighted hypergraph. Row labels are absent.
    h=dict(items);n=max(h).bit_length()
    def visit(parts):
        while True:
            masks=[sum(1<<i for i in p) for p in parts];colors={t:(w,tuple((t&m).bit_count() for m in masks)) for t,w in items};new=[]
            for p in parts:
                bins=defaultdict(list)
                for i in p:bins[tuple(sorted(colors[t] for t in h if t>>i&1))].append(i)
                new.extend(bins[k] for k in sorted(bins))
            if len(new)==len(parts):break
            parts=new
        for i,p in enumerate(parts):
            if len(p)>1:
                reps=[]
                for x in p:
                    if not any(all(h.get(t^((1<<x)|(1<<y)) if ((t>>x)^(t>>y))&1 else t)==w for t,w in items) for y in reps):reps.append(x)
                return min(visit(parts[:i]+[[x],[y for y in p if x!=y]]+parts[i+1:]) for x in reps)
        order=[p[0] for p in parts];return tuple(sorted((sum(1<<j for j,i in enumerate(order) if t>>i&1),w) for t,w in items))
    return visit([list(range(n))])


def main():
    g,*_=families(PARENTS[0],9,(2,32,34));v=1<<len(g);A,w=build(g,3);print('parent widths, keys, entries',w,len(A),sum(map(len,A.values())))
    results=[];lookups=[]
    for s in (1536,3584):
        h=extend(g,s);B,q=transport(A,w,s,v);assert (B,q)==build(h,2)
        out=Counter();choices={}
        for t in B:
            if signature(B[t],q)[0]:continue
            H=transport(B,q,t,2*v,False);assert H==readout(extend(h,t))[0];k=canonical_table(key(H));out[k]+=1;choices[t]=k
        print('child',s,'keys, entries, stays, classes',len(B),sum(map(len,B.values())),sum(out.values()),len(out),flush=True);results.append(out);lookups.append(choices)
    a,b=results;common=a.keys()&b.keys();print('shared classes, weights',len(common),sum(a[k] for k in common),sum(b[k] for k in common));print('exclusive classes, weights',len(a)-len(common),sum(a[k] for k in a.keys()-common),len(b)-len(common),sum(b[k] for k in b.keys()-common));print('common unequal',sum(a[k]!=b[k] for k in common))
    p,q=lookups;print('same support, same dest/different, only first/second',sum(p[k]==q[k] for k in p.keys()&q.keys()),sum(p[k]!=q[k] for k in p.keys()&q.keys()),len(p.keys()-q.keys()),len(q.keys()-p.keys()))
    extra=Counter(p[k] for k in p.keys()-q.keys());print('25 extra choices: shared/exclusive weights, destinations',sum(v for k,v in extra.items() if k in common),sum(v for k,v in extra.items() if k not in common),len(extra))
    for c,d in [(a,b),(b,a)]:print('exclusive example grade-increase total, class weight',next(((sum(w for t,w in k),c[k]) for k in sorted(c.keys()-d.keys())),None))

if __name__=='__main__':main()
