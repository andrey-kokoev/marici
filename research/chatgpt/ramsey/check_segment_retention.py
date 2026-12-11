"""Compare one-stage retention at [3,6]. Generate parent, never read a matrix.
Allow one last unpaired arm. Test a two-pair extension by enumerating local supports.
"""
from itertools import combinations_with_replacement
from collections import Counter
from check_segment_forest_growth import pack,shape,grow,stage,paths,masks,independence

def parent():
    pent=stage([2,1],3)[0]; path=min(p for p in paths(pent,31) if len(p)==3)
    return pack(grow(pent,masks(path)),5,True)[0]

from ramsey_matrix_layout import by_label


def retain(g,ids,*,layout=None):
    # ids declares the old labels in the new core's coordinate order.
    g=by_label(g,layout)
    return [sum(1<<j for j,y in enumerate(ids) if g[x]>>y&1) for x in ids]

def measure(g,fixed=False):
    k=6;n=len(g);F=(1<<n)-1;alpha=independence(g)
    opts=[a for a in range(1,F+1) if (not fixed or a.bit_count()==4) and a.bit_count()==alpha(a)]
    def legal(arms):
        arr=[(0,0)]
        for a in arms:arr += [(m|a,t+1) for m,t in arr]
        return all(alpha(F^m)+t<k for m,t in arr)
    pairs=[]
    for a,b in combinations_with_replacement(opts,2):
        if not legal([a,b]):continue
        sh=shape(g,a,b)
        if sh:pairs.append((sh,a,b))
    pairs.sort(key=lambda x:(tuple(-t for t in x[0]),x[1:]))
    best=[];first=None;follow=0
    for ix,(sh,a,b) in enumerate(pairs):
        if len(best)<2:best=[a,b]
        for _,c,d in pairs[ix:]:
            if legal([a,b,c,d]):
                follow+=1
                if first is None:first=[a,b,c,d];best=first
        if len(best)<3:
            for c in opts:
                if legal([a,b,c]):best=[a,b,c];break
    if not pairs and opts:best=[opts[0]]
    out=grow(g,best);assert all(not (out[i]&out[j]) for i,r in enumerate(out) for j in range(i) if r>>j&1)
    assert independence(out)((1<<len(out))-1)<k
    return len(pairs),follow,len(out),best

if __name__=='__main__':
    g=parent();results=Counter()
    for omit in [None,*range(13)]:
        h=retain(g,[i for i in range(13) if i!=omit]);
        for fixed in (True,False):
            count,follow,size,arms=measure(h,fixed);results[(len(h),fixed,count,follow,size)]+=1
            if omit in (None,0):print(omit,fixed,count,follow,size,arms,flush=True)
    print(results)
