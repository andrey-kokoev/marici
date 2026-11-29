"""Parent-only conjunction recognizer. Control record 3 deletion (0,9); fresh panel record 4, all two-deletions. Freeze predictions before scoring. No compatibility table in fitting."""
from r37_recognize_axes import *

def joint(a):
 I=independent_sets(a);n=len(a);cnf=[[-i-1,-j-1] for i,j in combinations(range(n),2) if a[i]>>j&1]+[[i+1 for i in ids(s)] for s in I if s.bit_count()==6]
 with Glucose4(bootstrap_with=cnf) as z:
    sat=lambda *l:z.solve(assumptions=list(l))
    if not sat():return []
    live=sum(1<<i for i in range(n) if sat(i+1));common=next((i for i in ids(live) if not sat(-i-1)),None)
    if common is None:return []
    F={s&live for s in I if s.bit_count()==5};D=[s for s in F if not any(t!=s and t&s==t for t in F)];singles=sorted(next(ids(s)) for s in D if s.bit_count()==1);answers=[]
    for q in singles:
        need=[j for j in singles if not sat(q+1,j+1)]
        if not need or not sat(*(j+1 for j in need)):continue
        for k in range(1,len(need)+1):
            T=next((t for t in combinations(need,k) if all(not sat(*(i+1 for i in t),-j-1) for j in need if j not in t)),None)
            if T:break
        if len(T)<2:continue
        # A complete two-axis test needs opposite classes to hit all residual fives.
        def miss(t,d):return sat(*(j+1 for j in t),*(-j-1 for j in ids(d)))
        if any(miss(T,d) and miss((q,),d) for d in D):continue
        if not any(sat(-q-1,-j-1) for j in T):continue # require a third class
        answers.append((q,T,need,common))
    return answers

def check(a,sol):
 q,T,_,_=sol;L=options(a);F=future(a,L);M=sum(1<<i for i in T);pred=lambda s,t:bool((s>>q&1 and t&M==M) or (t>>q&1 and s&M==M));n=len(a)
 for s,t in product(L,repeat=2):
    assert (t in F[s])==pred(s,t) and (t|1<<n) not in F[s]
 return 2*len(L)**2
if __name__=='__main__':
 lines=SRC.read_text().splitlines();G=decode(lines[3]);V=[i for i in range(22) if i not in (0,9)];a=induce(G,V);sol=joint(a);print('control',[(V[q],[V[i] for i in T],[V[i] for i in need],V[c]) for q,T,need,c in sol]);assert sol;check(a,sol[0]);G=decode(lines[4]);panel=[]
 for d in combinations(range(22),2):
    V=[i for i in range(22) if i not in d];a=induce(G,V);r=joint(a)
    if r:panel.append((d,a,r[0]))
 print('locked',len(panel),'of 231',flush=True);print('verified verdicts',sum(check(a,r) for _,a,r in panel),'marker lengths',Counter(len(r[1]) for _,_,r in panel))
