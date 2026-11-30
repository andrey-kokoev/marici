"""Classify legal 18th-label neighborhoods of the three shift-fixed parent types."""
from collections import Counter

N=17
for distances,mult in [((1,4),4),((1,5),8),((1,3,5),8)]:
    independent=[0]
    for j in range(N):
        neighbors=sum(1<<i for i in range(j) if min(j-i,N-j+i) in distances)
        independent += [s|(1<<j) for s in independent if not s&neighbors]
    assert max(s.bit_count() for s in independent)==6
    six=[s for s in independent if s.bit_count()==6]
    missed={s:sum(not (s&t) for t in six) for s in independent}
    legal={s for s in independent if missed[s]==0}
    print('minimum six-sets missed by neighborhood size 0..6:',[min(v for s,v in missed.items() if s.bit_count()==k) for k in range(7)])
    def shift(s,i):return ((s<<i)|(s>>(N-i)))&((1<<N)-1)
    reps=sorted(s for s in legal if s==min(shift(s,i) for i in range(N)))
    assert len(reps)*N==len(legal)
    print(distances,'six',len(six),'independent',len(independent),'legal',len(legal),'weighted',mult*len(legal),'shift records by size',sorted(Counter(s.bit_count() for s in reps).items()))
    print('smallest',next(([i for i in range(N) if s>>i&1] for s in sorted(reps,key=lambda x:(x.bit_count(),x))),None))
