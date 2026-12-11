"""Reject column-16 prefixes by eliminating hypothetical neighbor variables.
No column-17 assignments or neighborhoods are enumerated. Vertex labels 0..14.
"""
from itertools import combinations
from derive_frame_extension import main

def sat_by_resolution(clauses):
    # Positive and negative literals use separate bit masks. Resolve x with
    # not x, discard tautologies and supersets. Empty clause = impossible.
    cs=set(clauses);peak=0
    while cs:
        small=[]
        for p,n in sorted(cs,key=lambda c:(c[0]|c[1]).bit_count()):
            if not(p|n):return False,peak
            if not any(not((q&~p)|(m&~n)) for q,m in small):small.append((p,n))
        peak=max(peak,len(small));vars=0
        for p,n in small:vars|=p|n
        v=min((1<<i for i in range(vars.bit_length()) if vars>>i&1),key=lambda b:sum(bool(p&b) for p,n in small)*sum(bool(n&b) for p,n in small))
        pos=[(p^v,n) for p,n in small if p&v];neg=[(p,n^v) for p,n in small if n&v];cs={(p,n) for p,n in small if not (p|n)&v}
        for p,n in pos:
            for q,m in neg:
                if not ((p|q)&(n|m)):cs.add((p|q,n|m))
    return True,peak

def main_test():
    a=main();ids=list(range(2,17));g=[sum((a[i]>>j&1)<<k for k,j in enumerate(ids)) for i in ids]
    edges=[(0,1<<i|1<<j) for i,j in combinations(range(15),2) if g[i]>>j&1];groups={}
    for t in (4,5):groups[t]=[sum(1<<i for i in q) for q in combinations(range(15),t) if all(not(g[i]>>j&1) for i,j in combinations(q,2))]
    base=edges+[(q,0) for q in groups[5]]
    def check(r,b):
        # An existing red edge from a confirmed red neighbor forces blue in
        # column 16, even if that cell has not yet been explicitly written.
        for i in range(15):
            if r>>i&1:b|=g[i]
        assert not r&b
        return [sat_by_resolution(base+extra)[0] for extra in ([(0,1<<i) for i in range(15) if r>>i&1],[(q,0) for q in groups[4] if not q&~b])]
    for s in [(0,1,2,3),(3,7,10,11)]:
        r=b=0;last=None
        for t in range(16):
            if t:
                if t-1 in s:r|=1<<(t-1)
                else:b|=1<<(t-1)
            res=check(r,b)
            if res!=last:print(s,t,'link red/blue feasible',res);last=res
            if not any(res):break
if __name__=='__main__':main_test()
