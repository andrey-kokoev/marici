"""24 -> 25: keep the four corners, one unspecified arm and the spokes
missed by the seed edge. Split the arm-copy pair. Maximize legal next
seed copies. Do not mark a second pair or prescribe the lost center."""
from collections import Counter
from pathlib import Path
import json
from check_spoke_corner_pair_write import build_to_24,cliques,add55,verify
from check_spoke_last_copy_repair import copies,legal


def audit():
    g,S,A=build_to_24(); seed=set(range(5)); V=set(range(len(g)))
    corners={i for i in A if len(g[i]&A)==3}; arms=A-corners
    spokes=S-A; on=spokes-g[0]-g[1]; older={19,20}
    old=copies(g,S,seed); mask=lambda r: sum(1<<i for i in r)
    ms=[mask(r) for _,r in old]; full=(1<<len(old))-1
    blocks=[]
    for b in (True,False):
        blocks.append([(t,sum(1<<j for j,s in enumerate(ms) if s&t==(t if b else 0)))
                       for t in map(mask,cliques(g,V,3,b))])
    def score(r):
        s=mask(r); n=0
        for b,group in zip((True,False),blocks):
            ok=full
            for t,idx in group:
                if s&t==(t if b else 0): ok &= ~idx
            n+=ok.bit_count()
        return n
    allrows=[r for i in arms for r in legal(g,corners|{i},arms-{i}) if len(r&older)==1]
    pool=[r for r in allrows if r&spokes==on]
    scores=[(r,score(r)) for r in pool]; high=max(n for r,n in scores)
    row,=[r for r,n in scores if n==high]
    assert len(pool)==95 and high==427 and max(n for r,n in scores if r!=row)==425
    assert {i:max(n for r,n in scores if i in r) for i in arms}=={1:191,4:427,5:323,7:360}
    assert len(allrows)==6717 and max(map(score,allrows))==696
    assert score(row|{19})==456
    h=add55(g,row); assert Counter(i for i,r in copies(h,S,seed))=={0:161,1:147,3:31,4:88}
    # Fixed triangles exclude either mutual link to any old exact copy of 2.
    family=[r for i,r in old if i==2]+[r for r in legal(g,row&S,S-row)]
    for b,t in [(True,{2,3,13}),(False,{1,7,8})]:
        assert t in cliques(g,V,3,b) and all(t<=r if b else t.isdisjoint(r) for r in family)
    assert len(row&{22,23})==1
    receipt=Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(h)]==json.loads(receipt.read_text())['first_contacts_per_row'][:25]
    verify(receipt)
    print('one arm / fixed spokes / older split:',len(pool),'best:',high)

if __name__=='__main__':
    audit()
