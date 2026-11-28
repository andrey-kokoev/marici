"""Exact private-demand criterion; compare one/two-site deletions at fixed k."""
from r36_patch_transfer import graphs,combinations,Counter
from functools import reduce
from operator import and_
def classify(g,deleted):
 V=sum(1<<i for i in range(17) if i not in deleted);ind=[]
 def visit(p,s):
    ind.append(s)
    while p:
        b=p&-p;p^=b;visit(p&~g[b.bit_length()-1],s|b)
 visit(V,0);F=[s for s in ind if s.bit_count()==5];L=[r for r in ind if all(r&q for q in F)];assert L
 core=reduce(and_,L);families=[]
 for M in L:
    if any(M!=r and M&r==M for r in L):continue
    K=0
    for q in F:
        t=M&q
        if t.bit_count()==1:K|=t
    families.append((M,K,all(K&q for q in F)))
 assert core==reduce(and_,(K for M,K,ok in families))
 tag='least' if core in L else 'within' if not all(ok for M,K,ok in families) else 'between'
 minimal=[r for r in L if all(r==s or r&s!=s for s in L)]
 return tag,core,F,minimal,families
if __name__=='__main__':
 bits=lambda x:[i for i in range(17) if x>>i&1];seen=set()
 for k in (1,2):
    counts=Counter()
    for idx,g in enumerate(graphs()):
        for t in combinations(range(17),k):
            tag,C,F,L,Ms=classify(g,t);counts[tag]+=1
            if tag!='least' and tag not in seen and len(L)<=3:
                seen.add(tag);print(tag,idx,t,'intersection',bits(C),'minimal',list(map(bits,L)),'miss',bits(next(q for q in F if not q&C)),'local',[(bits(M),bits(K),ok) for M,K,ok in Ms][:6])
    print('deleted',k,counts)
