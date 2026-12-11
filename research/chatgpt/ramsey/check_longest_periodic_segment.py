"""Try longer red path segments closed into rings. No witness data or desired
order as input. Preserve a common induced path; other old links are not fixed.
"""
from check_diagonal_segment_chain import choose,parent
from check_longest_segment_growth import independence

from ramsey_matrix_layout import by_label


def longest(g,*,layout=None):
    g=by_label(g,layout)
    # No induced path has more than twice the blue clique number: alternate
    # vertices are blue. Stop early only if that certified cap is attained.
    full=(1<<len(g))-1; cap=2*independence(g)(full);best=[]
    def visit(p,avail):
        nonlocal best
        if len(p)>len(best) or (len(p)==len(best) and p<best):best=p[:]
        if len(best)==cap:return
        x=p[-1];steps=avail&g[x];rest=avail&~g[x]
        while steps:
            b=steps&-steps;steps^=b;visit(p+[b.bit_length()-1],rest&~b)
    for x in range(len(g)):visit([x],full^(1<<x))
    return best

def rings(n,k):
    full=(1<<n)-1
    def rot(m,d):return ((m<<d)|(m>>(n-d)))&full
    def visit(mask,ds):
        # Stop extending a branch once red links already guarantee a triangle.
        if any(mask&rot(mask,d) for d in ds):return
        g=[rot(mask,i) for i in range(n)]; alpha=independence(g)
        # Each blue clique can be rotated to include vertex zero.
        if 1+alpha(full&~(mask|1))<k:yield tuple(ds),g
        for d in range(ds[-1]+1,n//2+1):yield from visit(mask|1<<d|1<<(n-d),ds+[d])
    yield from visit(2|1<<(n-1),[1])

def trial(g,k,*,layout=None):
    g=by_label(g,layout)
    old=longest(g);counts={};best=None
    for n in range(len(g)+k,len(g),-1):
        num=0
        for offsets,h in rings(n,k):
            num+=1;p=longest(h);score=(min(len(old),len(p)),-len(offsets))
            if best is None or score>best[0] or (score==best[0] and offsets<best[1]):
                best=score,offsets,h,p
        counts[n]=num
        if num:break
    if not best:print('no growth',k,counts);return
    (length,_),ds,h,p=best
    for i in range(length):
        for j in range(i):assert (g[old[i]]>>old[j]&1)==(h[p[i]]>>p[j]&1)
    assert not any(h[i]&h[j] for i in range(len(h)) for j in range(i) if h[i]>>j&1)
    blue=independence(h)((1<<len(h))-1);assert blue<k
    print('periodic',k,counts,'red distances',ds,'old path',len(old),'new path',len(p),'retained',length,'blue',blue,flush=True)
    return h

if __name__=='__main__':
    g=parent()
    for k in range(6,10):
        ring=trial(g,k);square=choose(g,k)
        # Keep the larger verified output. On a tie prefer the less disruptive square.
        name,g=max(((name,x) for name,x in [('square',square),('ring',ring)] if x is not None),key=lambda item:len(item[1]))
        print('selected',k,name,len(g),'root degree',g[0].bit_count(),flush=True)
