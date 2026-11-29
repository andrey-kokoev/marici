"""Positive conjunction markers on BOTH axes, from parent feasibility queries. Fresh records 5..12 in order; finish the first record with a proper double-joint certificate, otherwise abstain. No child scoring before panel lock."""
from r37_recognize_axes import *

def recognize2(a):
 n=len(a);I=independent_sets(a);C=[[-i-1,-j-1] for i,j in combinations(range(n),2) if a[i]>>j&1]+[[i+1 for i in ids(s)] for s in I if s.bit_count()==6]
 with Glucose4(bootstrap_with=C) as single:
    ask=lambda *ls:single.solve(assumptions=list(ls));live=sum(1<<i for i in range(n) if ask(i+1));common=next((i for i in ids(live) if not ask(-i-1)),None)
    if not live or common is None:return
    F={s&live for s in I if s.bit_count()==5};D=[m for m in F if not any(t!=m and t&m==t for t in F)];pos=lambda m:[i+1 for i in ids(m)]
    pair=C+[[(v+n if v>0 else v-n) for v in row] for row in C]+[pos(m)+[i+n for i in pos(m)] for m in D]
    with Glucose4(bootstrap_with=pair) as both:
        if not both.solve():return
        model=both.get_model();seeds=[sum(1<<i for i in range(n) if i+1+k in model) for k in (0,n)]
        def recover(s):
            missed=[m for m in D if not s&m]
            with Glucose4(bootstrap_with=C+[pos(m) for m in missed]) as z:
                forced=[i for i in pos(live) if not z.solve(assumptions=[-i])];
            for k in range(1,len(forced)+1):
                for T in combinations(forced,k):
                    if all(not ask(*T,*[-i for i in pos(m)]) for m in missed):return T
        A,B=map(recover,seeds)
        if not A or not B or min(len(A),len(B))<2 or ask(*A,*B):return
        if not any(ask(-i,-j) for i,j in product(A,B)):return
        # Check the reverse implication for arbitrary A,B moves, not just the seed.
        if any(ask(*A,*[-i for i in pos(m)]) and ask(*B,*[-i for i in pos(m)]) for m in D):return
        # Every compatible pair must be of opposite types. Exact conjunction flags.
        for k,T in enumerate((A,B)):
            for off in (0,n):
                h=2*n+1+k+2*(off>0);z=[i+off for i in T];
                for i in z:both.add_clause([-h,i]);
                both.add_clause([h]+[-i for i in z])
        l,r,ll,rr=range(2*n+1,2*n+5)
        if any(both.solve(assumptions=[-x,-y]) for x,y in product((l,rr),(r,ll))):return
        return tuple(i-1 for i in A),tuple(i-1 for i in B),common

def main():
 lines=SRC.read_text().splitlines();panel=[];tested=0
 for idx in range(5,13):
    g=decode(lines[idx]);
    for d in combinations(range(22),2):
        V=[i for i in range(22) if i not in d];a=induce(g,V);r=recognize2(a);tested+=1
        if r:panel.append((idx,d,V,a,r))
    if panel:break
 print('locked',len(panel),'tested',tested,flush=True);counts=Counter()
 for idx,d,V,a,(A,B,c) in panel:
    L=options(a);f=future(a,L);p=sum(1<<i for i in A);q=sum(1<<i for i in B)
    for s,t in product(L,repeat=2):
        expected=(s&p==p and t&q==q) or (s&q==q and t&p==p);assert ((t in f[s])==expected) and (t|1<<20) not in f[s];counts[True]+=expected;counts[False]+=2-expected
 if panel:
    idx,d,V,a,(A,B,c)=panel[0];print('first',idx,d,[[V[i] for i in T] for T in (A,B)],'common',V[c]);print('scores',counts)
if __name__=='__main__':main()
