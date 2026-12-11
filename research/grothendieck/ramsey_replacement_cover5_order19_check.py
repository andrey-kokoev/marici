"""Independent five-cover prediction by omitted-type orbits and subset sums.
No rank recurrence or search output required. Classes are labelled (|U|,|V|,|U&V|).
"""
from itertools import combinations
from pathlib import Path


def prediction():
    types=[s for s in range(32) if s.bit_count()>=3];reps={}
    for u,v in combinations(types,2):
        key=(*sorted((u.bit_count(),v.bit_count())),(u&v).bit_count());reps[key]=u,v
    out=set()
    for key,(u,v) in sorted(reps.items()):
        ns=[s for s in types if s not in (u,v)]
        # Z[T] marks the outside vertices avoiding every vertex of T.
        Z=[sum(1<<j for j,w in enumerate(ns) if not w&T) for T in range(32)]
        a=sum(1<<z.bit_count() for z in Z);bs=set()
        for d in range(32):
            keep=[z for t,z in enumerate(Z) if not t&d]; p=Z[d]
            while True:
                bs.add(sum(1<<(z&~p).bit_count() for z in keep))
                if p==0:break
                p=(p-1)&Z[d]
        print(key,a,len(bs));out.update((a,b) for b in bs)
    return out


if __name__=='__main__':
    path=Path(__file__).with_name('ramsey_replacement_cover5_order19_prediction.txt')
    found=prediction();assert min(a for a,b in found)>14000
    assert found=={tuple(map(int,s.split())) for s in path.read_text().splitlines()}
    print(len(found),'pairs; exact match with frozen prediction')
