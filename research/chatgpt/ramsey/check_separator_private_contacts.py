"""Fix the three common endpoint columns; minimize individual contacts at the two alternatives."""
from itertools import combinations
from check_separator_support_edges import audit


def probe(s,h,support,sep,flip,b,var,triangle,mark,cs):
    def pin(v,w):return (1 if w in h[v] else -1)*var[tuple(sorted((v,w)))]
    anchor=[pin(v,w) for v in support for w in (17,18,sep)];bits=[(v,w) for v in sorted(support) for w in (flip,20)]
    mins=[[],[],[]]
    for k in range(len(bits)+1):
        for sub in combinations(bits,k):
            subset=set(sub)
            if all(any(r<=subset for r in group) for group in mins):continue
            pins=triangle+anchor+[pin(*p) for p in sub];blocks=[not s.solve(assumptions=pins+[var[t,21]]) for t in (b,20)]
            for group,ok in zip(mins,blocks+[all(blocks)]):
                if ok and not any(r<=subset for r in group):group.append(subset)
    w,=(v for v in support if set(mark)<=h[v]);expected=[{(w,flip)},{(w,20)}]
    assert mins[2]==expected and flip in h[w] and 20 not in h[w]
    for endpoint in (flip,20):
        assert s.solve(assumptions=triangle[:-1]+anchor+[pin(w,endpoint)])
    print(mark,'witness',w,'minimal joint pins',mins[2]);return mins,w

if __name__=='__main__':
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):audit((i,j),True,probe)
