"""Select by longest induced path FIRST, then by order. Run on own outputs.
Squares: keep the first feasible repair budget, as in the diagonal experiment.
Rings: examine ALL legal sizes in the budget; no early stop at largest order.
"""
from check_diagonal_segment_chain import parent,extensions
from check_longest_periodic_segment import rings
from check_longest_segment_growth import independence
from itertools import combinations

from ramsey_matrix_layout import by_label


def red_path(g,cyclic=False,*,layout=None):
    g=by_label(g,layout)
    # For rings any path can be rotated so its first vertex has label zero.
    n=len(g);full=(1<<n)-1;best=()
    def dfs(p,av):
        nonlocal best
        if len(p)>len(best) or (len(p)==len(best) and p<best):best=p
        if len(p)+av.bit_count()<=len(best):return
        nb=g[p[-1]];c=av&nb
        while c:
            v=c&-c;c^=v;dfs(p+(v.bit_length()-1,),av&~nb&~v)
    for v in range(1 if cyclic else n):dfs((v,),full^(1<<v))
    return best

def candidates(g,k,*,layout=None):
    g=by_label(g,layout)
    for drop,edit in [(False,False),(False,True),(True,False),(True,True)]:
        found=False
        for _,h,*_ in extensions(g,k,drop,edit):
            found=True;yield 'square',h
        if found:break
    for n in range(len(g)+1,len(g)+k+1):
        for _,h in rings(n,k):yield 'ring',h

def run():
    g=parent()
    for k in range(6,10):
        best=None; bysize={};cnt=0
        for name,h in candidates(g,k):
            p=red_path(h,name=='ring');score=(len(p),len(h));cnt+=1
            bysize[len(h)]=max(bysize.get(len(h),0),len(p))
            tie=(name!='square',tuple(h),p)
            if best is None or score>best[0] or (score==best[0] and tie<best_tie):
                best=score,name,h,p;best_tie=tie
        if not best:print('stopped',k,len(g));break
        (length,size),name,h,p=best;blue=independence(h)((1<<size)-1)
        assert blue<k and all(not(h[i]&h[j]) for i,j in combinations(range(size),2) if h[i]>>j&1)
        assert all(bool(h[p[i]]>>p[j]&1)==(i==j+1) for i in range(length) for j in range(i))
        print(k,len(g),'candidates',cnt,'order:path',sorted(bysize.items()),'selected',name,size,length,'blue',blue,flush=True);g=h
if __name__=='__main__':run()
