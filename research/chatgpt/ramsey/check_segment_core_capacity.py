"""Classify pentagon cuts. Audit two-path and unrestricted triple attachments."""
from collections import Counter
from itertools import combinations_with_replacement
from check_longest_segment_growth import paths,stage,independence

def masks(p):return tuple(sum(1<<v for v in p[i::2]) for i in (0,1))
from ramsey_matrix_layout import by_label


def grow(core,arms,*,layout=None):
    # Arm masks name construction labels, not displayed columns.
    core=by_label(core,layout)
    n=len(core);out=list(core)+[0]*(1+len(arms))
    for j,a in enumerate(arms,n+1):
        out[n]|=1<<j;out[j]=a|(1<<n)
        for i in range(n):
            if a>>i&1:out[i]|=1<<j
    return out

def run():
    g=stage([2,1],3)[0];summary=Counter()
    for p in paths(g,31):
        h=grow(g,masks(p));alpha=independence(h)
        if alpha(255)>3:continue
        def ok(arms):
            subs=[(0,0)]
            for a in arms:subs += [(s|a,r+1) for s,r in subs]
            return all(r+alpha(255^s)<5 for s,r in subs)
        opts=[masks(q) for q in paths(h,255)]
        pathwins=sum(ok(x+y) for x,y in combinations_with_replacement(opts,2))
        triples=[a for a in range(256) if a.bit_count()==3 and alpha(a)==3]
        wins=sum(ok(x) for x in combinations_with_replacement(triples,4))
        summary[(len(p),sum(v.bit_count() for v in h)//2,pathwins,wins)]+=1
    print('length, red edges, legal path pairs, legal four-triple multisets: multiplicity');print(summary)
if __name__=='__main__':run()
