"""Count all legal next rows, without catalogue data. Apply the anchored-pair
rule to vertex 17 only. Vertex 18 must preserve [4,5]."""
from itertools import combinations
from check_mate_batch_symmetry import A
from check_pivot_preparation import blue_pair_templates

V=range(17)
def mask(q):return sum(1<<i for i in q)
def cliques(k,b):return [mask(q) for q in combinations(V,k) if all((j in A[i])==b for i,j in combinations(q,2))]
tri,quad=cliques(3,True),cliques(4,False)
rows=[r for r in range(1<<17) if all(r&t!=t for t in tri) and all(r&t for t in quad)]
pairs=[(mask(a),mask(p)) for a,(_,p) in blue_pair_templates(A).items()];starts=[r for r in rows if all(r&a or (r&p) in (0,p) for a,p in pairs)]
# Each bit indexes one possible row from vertex 18 to the old 17.
# If the mutual link is first, forbid a common first edge. If it is
# second, forbid a common second triangle. All other cliques were checked above.
full=(1<<len(rows))-1
block1={e:sum(1<<i for i,s in enumerate(rows) if e&s==e) for e in cliques(2,True)}
block2={t:sum(1<<i for i,s in enumerate(rows) if not t&s) for t in cliques(3,False)}
counts={True:[],False:[]};example=mask([0,1,3,6,7,11]);witness=None
for r in starts:
    a=b=full
    for e,S in block1.items():
        if e&r==e:a&=~S
    for t,S in block2.items():
        if not t&r:b&=~S
    counts[bool(r>>11&1)].append(a.bit_count()+b.bit_count())
    if r==example and a|b:
        mutual=bool(a);bits=a or b;s=rows[(bits&-bits).bit_length()-1];h=[set(n) for n in A]
        for row in (r,s+(int(mutual)<<17)):
            n=len(h);h.append({i for i in range(n) if row>>i&1});
            for i in h[n]:h[i].add(n)
        for k,color in ((4,True),(5,False)):assert not any(all((j in h[i])==color for i,j in combinations(q,2)) for q in combinations(range(19),k))
        witness=sorted(h[18])
for meet,c in counts.items():print('meet 11:',meet,'total:',len(c),'reach 19:',sum(x>0 for x in c),'min/max extensions:',min(c),max(c))
print('witness row 18:',witness)
