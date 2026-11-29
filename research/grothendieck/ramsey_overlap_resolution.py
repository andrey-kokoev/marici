"""Zero test, not inclusion-exclusion. A forbidden cube records pairs required
true/false for failure. If two cubes disagree on just one pair, their union
minus that pair is forbidden. Build a resolution DAG by splitting partial
assignments. Independently replay the ancestors of the empty cube."""
from itertools import combinations

def solve(n,j,k):
 P=list(combinations(range(n),2));ix={e:i for i,e in enumerate(P)};N=len(P);full=(1<<N)-1
 mask=lambda t:sum(1<<ix[e] for e in combinations(t,2))
 leaves=[(mask(t),0) for t in combinations(range(n),j)]+[(0,mask(t)) for t in combinations(range(n),k)];proof={};witness=[]
 def resolve(a,b):
    p=(a[0]&b[1])|(a[1]&b[0]);assert p.bit_count()==1
    z=((a[0]|b[0])^p,(a[1]|b[1])^p);return z
 def search(t,f,live):
    todo=[];best=None;v=0
    for a,b in live:
        if a&f or b&t:continue
        miss=(a&~t)|(b&~f);q=miss.bit_count()
        if not q:return a,b
        todo.append((a,b))
        if best is None or q<best:best=q;v=miss&-miss
    if not todo:witness.append(t);return None
    left=search(t,f|v,todo)
    if left is None or not left[1]&v:return left
    right=search(t|v,f,todo)
    if right is None or not right[0]&v:return right
    r=resolve(left,right);assert not(r[0]&~t or r[1]&~f);proof.setdefault(r,(left,right));return r
 z=search(0,0,leaves)
 if z is None:
    w=witness[-1];assert all(a&~w or b&w for a,b in leaves);return 'legal witness',w
 assert z==(0,0);base=set(leaves);used=set();stack=[z]
 while stack:
    c=stack.pop()
    if c in used:continue
    used.add(c)
    if c not in base:
        a,b=proof[c];assert resolve(a,b)==c;stack.extend((a,b))
 return 'empty cube',len(used-base),len(used&base)
if __name__=='__main__':
 for j,k in [(3,3),(3,4)]:
    for n in range(max(j,k),20):
        result=solve(n,j,k);print(j,k,n,result,flush=True)
        if result[0]=='empty cube':break
