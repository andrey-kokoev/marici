"""Exact all-horizon quotient when no three moves can be pairwise compatible. Frozen panel: every two-deletion of record 6; contrast its first three-deletion. No global threshold in acceptance condition."""
from collections import Counter
from itertools import combinations
from r37_future_equivalence import SRC,decode,induce,options,independent_sets,future

def compress(a):
 L=sorted(options(a));n=len(a);fives=[s for s in independent_sets(a) if s.bit_count()==5];M=[[int(all(x&(s|t) for x in fives))+2*int(not(s&t)) for t in L] for s in L];R=list(dict.fromkeys(map(tuple,M)));typ=[R.index(tuple(r)) for r in M];reps=[typ.index(i) for i in range(len(R))];Q=[[M[i][j] for j in reps] for i in reps];assert all(Q[typ[i]][typ[j]]==v for i,r in enumerate(M) for j,v in enumerate(r))
 stop=not any(Q[i][i] for i in range(len(Q))) and not any(Q[i][j] and Q[i][k] and Q[j][k] for i,j,k in combinations(range(len(Q)),3))
 return L,typ,Q,stop

def test(a):
 L,T,Q,stop=compress(a);F=future(a,L);n=len(a)
 for i,s in enumerate(L):
    for j,t in enumerate(L):assert Q[T[i]][T[j]]==int(t in F[s])+2*int((t|1<<n) in F[s])
 return len(L),len(Q),stop,sum(1 for i,j in combinations(range(len(Q)),2) if Q[i][j])
if __name__=='__main__':
 g=decode(SRC.read_text().splitlines()[6]);stats=Counter();h=Counter();ex=None
 for d in combinations(range(22),2):
    a=induce(g,[i for i in range(22) if i not in d]);m,q,ok,e=test(a);stats[ok]+=1
    if ok:h[q]+=1
    if ok and (ex is None or m-q>ex[0]-ex[1]):ex=(m,q,d,e)
 print('certificates',stats,'classes on certified inputs',sorted(h.items()),'largest absolute reduction',ex)
 V=[i for i in range(22) if i not in (18,19)];L,T,Q,ok=compress(induce(g,V));p=sum(1<<V.index(i) for i in (4,11));q=sum(1<<V.index(i) for i in (6,13));assert Q==[[0,0,0],[0,0,1],[0,1,0]] and ok and all(t==(1 if s&p==p else 2 if s&q==q else 0) for s,t in zip(L,T));print('concrete classes',Counter(T))
 a=induce(g,list(range(3,22)));print('19-site control',test(a))
