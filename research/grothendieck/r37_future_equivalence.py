"""Compare distinct legal parents on ALL named future attachments, not just existence.
At order 20 the known R(3,7)=23 bounds future length by two. The test does not derive that bound.
"""
from itertools import combinations
from r37_chart_reach import decode,SRC

def independent_sets(a):
    def visit(p,s):
        yield s
        while p:
            b=p&-p;p^=b;yield from visit(p&~a[b.bit_length()-1],s|b)
    return list(visit((1<<len(a))-1,0))
def options(a):
    if any(i<j and a[i]>>j&1 and a[i]&a[j] for i in range(len(a)) for j in range(len(a))):return None
    I=independent_sets(a)
    if any(x.bit_count()>6 for x in I):return None
    six=[x for x in I if x.bit_count()==6];return frozenset(x for x in I if all(x&q for q in six))
def attach(a,s):return [v|((s>>i&1)<<len(a)) for i,v in enumerate(a)]+[s]
def future(a,L):return {s:options(attach(a,s)) for s in L}
def induce(a,V):return [sum((a[i]>>j&1)<<k for k,j in enumerate(V)) for i in V]
if __name__=='__main__':
    found=False
    for idx,line in enumerate(SRC.read_text().splitlines()):
        g=decode(line)
        for deleted in combinations(range(22),2):
            V=[i for i in range(22) if i not in deleted];a=induce(g,V);L=options(a);assert L;A=future(a,L);assert any(A.values())
            for i,j in combinations(range(20),2):
                b=a.copy();b[i]^=1<<j;b[j]^=1<<i
                if options(b)!=L or future(b,L)!=A:continue
                print('record, deleted, changed (original labels), old bit',idx,deleted,(V[i],V[j]),a[i]>>j&1);print('one-step',len(A),'two-step',sum(map(len,A.values())),'legal one-step masks, second-step multiplicity',sorted((hex(s),len(t)) for s,t in A.items()));print('degrees before/after',[(a[z].bit_count(),b[z].bit_count()) for z in (i,j)]);found=True;break
            if found:break
        if found:break
    assert found
    g=decode(SRC.read_text().splitlines()[0]);V=[k for k in range(22) if k not in (0,14)];a=induce(g,V);b=a.copy();i,j=V.index(9),V.index(20);assert a[i]>>j&1;b[i]^=1<<j;b[j]^=1<<i
    L=options(a);assert len(L)==3 and options(b)==L;A=future(a,L);B=future(b,L);assert sum(map(len,A.values()))==4 and all(not q for q in B.values());print('contrast: delete (0,14), remove (9,20); same three first moves; second moves 4 vs 0')
