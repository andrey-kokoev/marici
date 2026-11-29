"""A local satisfiability test on the eight marked arrows, not a global symmetry on 3 red and 4 blue ranks. Separate reversal of a presentation from color duality of a rule."""
from itertools import permutations,product
from pathlib import Path
import json
D=Path(__file__).resolve().parents[1]/'results'
def run():
    src=json.loads((D/'ramsey_marked_147_crossed.json').read_text());direct,cross=([tuple(p) for p in m] for m in src['matchings']);rev=lambda p:p[::-1];arrows=direct+cross+list(map(rev,direct+cross));I=direct[0];duals=[]
    for flip in [0,1]:
        rename={};
        for i,(b,_) in enumerate(direct):r=direct[i^flip][1];rename[b]=r;rename[r]=b
        duals.append(lambda p,m=rename:tuple(m[v] for v in p))
    receipts=[]
    for f,r in product(permutations(cross),permutations(map(rev,cross))):
        y={};
        for u,v in zip(direct+list(map(rev,direct)),f+r):y[u]=v;y[v]=u
        assert all(y[y[u]]==u and sum(x!=w for x,w in zip(u,y[u]))==1 for u in arrows)
        if y[I]!=cross[0]:continue
        comm=all(y[rev(u)]==rev(y[u]) for u in arrows);equiv=[all(y[dual(u)]==dual(y[u]) for u in arrows) for dual in duals];xy=y[rev(I)];yx=rev(y[I]);
        # Include the contextual closure: if a quotient identifies both paths it identifies every (XY)^2 mate, while preserving X and Y.
        mate=lambda u:rev(y[rev(y[u])]);orbits=set(tuple(sorted([u,mate(u)])) for u in arrows);assert all(mate(mate(u))==u for u in arrows)
        receipts.append(dict(reverse_then_cross=xy,cross_then_reverse=yx,commutes=comm,dual_equivariant=equiv,commuting_quotient_classes=len(orbits),source_mark_classes=sorted(orbits)))
    assert len(receipts)==2 and {(r['commutes'],tuple(r['dual_equivariant']),r['commuting_quotient_classes']) for r in receipts}=={(True,(False,False),8),(False,(True,True),4)};dual,=filter(lambda x:all(x['dual_equivariant']),receipts);p=dual['reverse_then_cross'];q=dual['cross_then_reverse'];assert p==('R1','B3') and q==('R2','B1');
    # Added reverse law: query the addressed BorN on the full realization. Compare separate evaluations; never query one reference twice per realization.
    def request(u):
        sender,recipient=u;assert sender.startswith('R') and recipient.startswith('B');return lambda full:False if full[recipient][0]=='N' else full[recipient][1]
    options=[('N',None),('B',False),('B',True)];cases=[]
    for a,b in product(options,repeat=2):
        full={'B1':a,'B3':b};cases.append(dict(bindings=full,xy=request(p)(full),yx=request(q)(full)))
    assert sum(c['xy']!=c['yx'] for c in cases)==4;out=dict(scope='Local one-reference redirect hypothesis plus exact duality as an optional axiom. No source typing of the N slots inferred.',source_audit=dict(session='01a05810-d01e-796d-9628-5f79ec531176',role='user',locators=[148583,164085,164088,164091,164104,164177,164180],finding='BorN pool named; concrete caller example is B to RorN. N declines negation generally. An analogical colored reverse response is not a wiring specification.'),exhaustive_rules=receipts,dual_response_cases=cases);(D/'ramsey_marked_147_reverse_dual.json').write_text(json.dumps(out,indent=1)+'\n');print([(r['reverse_then_cross'],r['cross_then_reverse'],r['commutes'],r['dual_equivariant']) for r in receipts]);print(next(c for c in cases if c['bindings']=={'B1':('B',True),'B3':('N',None)}))
if __name__=='__main__':run()
