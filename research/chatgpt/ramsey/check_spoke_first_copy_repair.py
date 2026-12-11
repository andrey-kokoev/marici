"""25 -> 26. Repair the first unavailable seed copy. Retain both pair
splits from the preceding write, without prescribing their orientations.
Maximize the number of legal next exact seed copies."""
from collections import Counter
from pathlib import Path
import json
from check_spoke_opposite_corner_pair_write import build_to_25
from check_spoke_last_copy_repair import repairs, copies, add55, verify
from check_spoke_seed_edge_completion import after


def select(g,S,seed,pairs):
    options = repairs(g,S,seed)
    pool = [r for _,_,r in options if all(len(r&p)==1 for p in pairs)]
    scored = [(r,len(copies(add55(g,r),S,seed))) for r in pool]
    best = max(c for _,c in scored)
    winner, = [r for r,c in scored if c==best]
    return winner,options,scored


def audit():
    g,S,A = build_to_25(); seed = set(range(5)); pairs = [{19,20},{22,23}]
    prior = [s-{24} for s in g[:24]]
    assert {i for i,r in copies(prior,S,seed)}==seed
    assert {i for i,r in copies(g,S,seed)}==seed-{2}
    assert all(len(g[24]&p)==1 for p in pairs)
    row,options,scored = select(g,S,seed,pairs)
    assert Counter((i,v) for i,v,r in options)=={(2,7):16,(2,8):82}
    assert sorted(c for _,c in scored)==[166,177,186,212]
    assert all(v==8 for _,v,r in options if any(r==x for x,c in scored))
    exact = [s for _,s in copies(g,S,seed)]
    counts = [(r,len(list(after(g,exact,r)))) for _,_,r in options]
    assert all((r,c) in counts for r,c in scored)
    assert max(c for _,c in counts)==359
    younger = [c for r,c in counts if len(r & pairs[1])==1]
    assert len(younger)==13 and younger.count(max(younger))==2 and max(younger)==212
    h=add55(g,row)
    assert Counter(i for i,s in copies(h,S,seed))=={0:48,1:161,3:3}
    next_options=repairs(h,S,seed)
    least=min(len(r&h[-1]) for _,_,r in next_options)
    second,=[r for _,_,r in next_options if len(r&h[-1])==least]
    out=add55(h,second)
    receipt=Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(out)]==json.loads(receipt.read_text())['first_contacts_per_row'][:27]
    verify(receipt)
    print('both splits: next copy counts', sorted(c for _,c in scored))

if __name__=='__main__':
    audit()
