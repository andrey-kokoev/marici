"""Pair two arm supports if their induced red graph is a union of paths.
Allow a singleton as a length-one segment; color each component alternately.
Test a greedy packing, not a backtracking completion search.
"""
from itertools import combinations
from collections import Counter
from check_segment_core_capacity import grow,masks
from check_longest_segment_growth import stage,paths,independence

def shape(g,a,b):
    if a&b:return ()
    left=a|b;sizes=[]
    while left:
        todo=left&-left; seen=0; degree=0
        while todo:
            z=todo&-todo;todo^=z;i=z.bit_length()-1;seen|=z
            nb=g[i]&(a|b);d=nb.bit_count()
            if d>2:return ()
            degree+=d;todo|=nb&~seen
        size=seen.bit_count()
        if degree!=2*(size-1):return ()
        sizes.append(size);left&=~seen
    return tuple(sorted(sizes,reverse=True))

from ramsey_matrix_layout import by_label


def pack(g,k,preserve=False,*,layout=None):
    # The final two score fields are masks of construction labels.
    g=by_label(g,layout)
    n=len(g);f=(1<<n)-1;alpha=independence(g)
    opts=[sum(1<<i for i in sub) for sub in combinations(range(n),k-2)]
    opts=[a for a in opts if alpha(a)==k-2];pairs=[]
    for a,b in combinations(opts,2):
        lens=shape(g,a,b)
        if lens:pairs.append((lens,a,b))
    arms=[];hist=[];d=[r.bit_count() for r in g];subs=[(0,0)]
    while len(arms)+2<k:
        choices=[]
        for lens,a,b in pairs:
            dd=[x+int(bool((a|b)>>i&1)) for i,x in enumerate(d)]
            if max(dd)>=k:continue
            new=[(m|x,j+1) for m,j in subs for x in (a,b)]+[(m|a|b,j+2) for m,j in subs]
            if any(j+alpha(f^m)>=k for m,j in new):continue
            # Consume capacity evenly first; prefer longest segments on ties.
            room=0
            if preserve and len(arms)+4==k-1 and sum(k-1-x for x in dd)==2*(k-2):
                # Two final disjoint arms must fill all remaining old degree slots.
                # Count ways to split that residual forest. Do not test future blue groups here.
                if all(k-1-x<=1 for x in dd):
                    remaining=sum(1<<i for i,x in enumerate(dd) if x<k-1)
                    room=sum((c|e)==remaining for _,c,e in pairs)
            choices.append(((-room,sum(x*x for x in dd),tuple(-z for z in lens),a,b),lens,a,b,dd,new))
        if not choices:break
        _,lens,a,b,d,new=min(choices);arms.extend([a,b]);hist.append(lens);subs+=new
    out=grow(g,arms);assert all(not(out[i]&out[j]) for i,j in combinations(range(len(out)),2) if out[i]>>j&1)
    blue=independence(out)((1<<len(out))-1);assert blue<k
    return out,hist,blue

if __name__=='__main__':
    pentagon=stage([2,1],3)[0];summary=Counter()
    for p in paths(pentagon,31):
        if len(p) not in (3,4):continue
        core=grow(pentagon,masks(p))
        for preserve in (False,True):
            out,h,blue=pack(core,5,preserve);summary[(len(p),preserve,tuple(h),len(out),blue)]+=1
    print(summary)
