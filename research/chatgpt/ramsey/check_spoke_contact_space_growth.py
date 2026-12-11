"""Contact-space diagnostics only. Use the same eight named coordinates at
every stage. Test even arbitrary permutations, not just marked-square maps."""
from itertools import permutations, combinations
from collections import Counter
from check_marked_round_trip import round_trip

def span(rows):
    s={0}
    for r in rows:s|={x^r for x in s}
    return s

def labels(x):return tuple(i for i in range(8) if x>>i&1)

def dim(s):return len(s).bit_length()-1

_,_,g=round_trip((3,5),return_states=True)
r={v:sum(1<<i for i in g[v] if i<8) for v in range(8,24)}
A=span(r[v] for v in range(8,13));B=span(r[v] for v in range(19,24));s={0};prev=8
for stop in (13,14,17,18,19,24):
    b=span(r[v] for v in range(prev,stop));old=s;s=span([*s,*b]);print(prev,stop,'batch rank',dim(b),'already in prior span',dim(b&old),'total',dim(s));prev=stop
print('intersection',[(labels(x),[q for q in combinations(range(19,24),1) if r[q[0]]==x]) for x in (A&B)-{0}]);
for x in (A&B)-{0}:
    from functools import reduce
    from operator import xor
    for group in (range(8,12),range(19,24)):
        print('shared word',labels(x),'via',next(q for k in range(1,len(group)+1) for q in combinations(group,k) if reduce(xor,(r[v] for v in q),0)==x))
# Does XOR preserve the single-row [4,5] obligations on the actual 19?
full={v:sum(1<<i for i in g[v] if i<19) for v in range(19,24)}
tests={c:[sum(1<<i for i in q) for q in combinations(range(19),k) if all((j in g[i])==c for i,j in combinations(q,2))] for c,k in [(True,3),(False,4)]}
for k in range(6):
    valid=[]
    for q in combinations(range(19,24),k):
        w=0
        for v in q:w^=full[v]
        if all(w&t!=t for t in tests[True]) and all(w&t for t in tests[False]):valid.append(q)
    print('legal XORs, weight',k,valid)
counts=Counter();marked=Counter();square=Counter();S=set(range(5));pairs=list(combinations(range(8),2));basis=[r[v] for v in range(8,12)]
for p in permutations(range(8)):
    img=span(sum(1<<p[i] for i in labels(w)) for w in basis);d=dim(img&B);counts[d]+=1
    if all((j in g[i])==(p[j] in g[p[i]]) for i,j in pairs):
        square[d]+=1
        if {p[i] for i in S}==S:marked[d]+=1
print('intersection dims for all permutations',counts,'square',square,'square+seed',marked)
