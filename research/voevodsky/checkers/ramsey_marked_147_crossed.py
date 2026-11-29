"""A pair of directed encounters has two color-respecting matchings. Non-selected references are NOT labeled neutral. Letter order is application order."""
from ramsey_marked_rank_transport import labels,rows,D
from itertools import combinations,permutations
from collections import Counter
import json

def run():
    old=json.loads((D/'ramsey_marked_rank_transport.json').read_text());assert ['B1','R1'] in old['direct_crossings'] and ['B3','R2'] in old['direct_crossings'];ct=Counter();examples={};seen=None
    for a in rows:
        moves=[];t=labels(a)
        for r in rows:
            if sum(abs(x-y) for x,y in zip(r,a))!=1:continue
            i,=set(a)-set(r);j,=set(r)-set(a);moves.append((i,j,t[j-1],t[i-1]))
        for (i,j,b0,r0),(k,l,b1,r1) in combinations(moves,2):
            if len({i,j,k,l})!=4:continue
            end=tuple(sorted((set(a)-{i,k})|{j,l}));ok=end in rows;ct[str(ok)]+=1;examples.setdefault(str(ok),dict(start=a,slides=[[i,j],[k,l]],end=end))
            if a==(1,4,7) and {(i,j),(k,l)}=={(1,2),(4,5)}:seen=(a,i,j,k,l)
    assert seen and len(ct)==2;b=('B1','B3');r=('R1','R2');slots=(b[0],r[0],r[1],b[1]);mate={s:t for x,y in [b,r] for s,t in [(x,y),(y,x)]};
    def view(v):return ''.join(s[0] if s in v else '-' for s in slots)
    matchings=[list(zip(b,p)) for p in permutations(r)];assert [list(map(view,m)) for m in matchings]==[['BR--','--RB'],['B-R-','-R-B']];
    def state(a,w,rule):
        for op in w:
            i,j=a
            if op=='X':a=(j,i)
            elif rule=='retain requester' or i in b:a=(i,mate[j])
            else:a=(mate[i],j)
        return a
    receipts={};arrows=[(x,y) for x in b for y in r]+[(y,x) for x in b for y in r];
    for rule in ['retain blue','retain requester']:
        for a in arrows:
            assert state(a,'XX',rule)==state(a,'YY',rule)==a;assert (state(a,'XY',rule)==state(a,'YX',rule))==(rule=='retain blue')
        a=arrows[0];read={w or 'I':state(a,w,rule) for w in ['','X','Y','XY','YX','XX','YY']};receipts[rule]=dict(readings=read,compare_X=[(read[x],read[y]) for x,y in [('I','X'),('Y','YX')]],compare_Y=[(read[x],read[y]) for x,y in [('I','Y'),('X','XY')]])
    # The physical port mask sees endpoint set only. Complement in the two-by-two matching changes both endpoint references.
    out=dict(slots=slots,matchings=matchings,views=[list(map(view,m)) for m in matchings],receipts=receipts,disjoint_slide_pairs_by_joint_legality=ct,examples=examples,scope='Masks displayed in role order; not literal sheet column order, and not N responses. X/Y here test candidate relational actions, not an established BR/NN reading.');(D/'ramsey_marked_147_crossed.json').write_text(json.dumps(out,indent=1)+'\n');print(out)
if __name__=='__main__':run()
