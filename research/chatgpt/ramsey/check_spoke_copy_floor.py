"""Count exact seed-copy continuations by center and by sign of the new link."""
from collections import Counter
from pathlib import Path
import json
from check_spoke_copy_loss_entry import build_to_24, copies, legal, cliques, add55, verify


def profiles(g,S,A,seed,older):
    corners={i for i in A if len(g[i]&A)==3}; arms=A-corners
    old=copies(g,S,seed); mask=lambda q: sum(1<<i for i in q)
    masks=[mask(r) for i,r in old]; full=(1<<len(old))-1
    centers={i:sum(1<<j for j,(k,r) in enumerate(old) if k==i) for i in seed}
    blocks=[]
    for b in (True,False):
        blocks.append([(t,sum(1<<i for i,s in enumerate(masks) if s&t==(t if b else 0)))
                       for t in map(mask,cliques(g,set(range(len(g))),3,b))])
    rows=[]
    for arm in arms:
        for r in legal(g,corners|{arm},arms-{arm}):
            if older is not None and len(r&older)!=1: continue
            s=mask(r); d=Counter()
            for b,group in zip((True,False),blocks):
                ok=full
                for t,idx in group:
                    if s&t==(t if b else 0): ok &= ~idx
                for i,c in centers.items(): d[i]+=(ok&c).bit_count()
            rows.append((r,d))
    return rows,Counter(i for i,r in old)


def audit():
    g,S,A=build_to_24(); seed=set(range(5)); sp=S-A
    rows,before=profiles(g,S,A,seed,None)
    weak,=[i for i in seed if before[i]==min(before.values())]
    pool=[(r,d) for r,d in rows if set(+d)==seed-{weak}]
    cost=min(len(r&sp) for r,d in pool)
    small=[(r,d) for r,d in pool if len(r&sp)==cost]
    floors={p:max(min((+d).values()) for r,d in small if r&sp==p)
            for p in {frozenset(r&sp) for r,d in small}}
    high=max(floors.values()); top=[(r,d) for r,d in small if min((+d).values())==high]
    assert (len(rows),len(pool),cost,len(small),len(top))==(13117,566,2,58,6)
    assert weak==2 and sum(len(+d)==5 for _,d in rows)==1668
    assert floors=={frozenset(p):v for p,v in [((8,10),16),((8,11),16),((9,12),4),((11,12),31)]}
    for r,d in small:
        assert +d==Counter(i for i,s in copies(add55(g,r),S,seed))
    split=[(r,sum(d.values())) for r,d in top if len(r&{19,20})==1]
    assert sorted(n for r,n in split)==[377,427]
    row,=[r for r,n in split if n==max(k for _,k in split)]
    assert max(sum(d.values()) for r,d in top)==456
    h=add55(g,row); receipt=Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(h)]==json.loads(receipt.read_text())['first_contacts_per_row'][:25]
    verify(receipt)
    print('weak center',weak,'minimum spokes',cost,'best minimum next copies',high)

if __name__=='__main__':
    audit()
