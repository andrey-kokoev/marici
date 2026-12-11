"""Check the same five-label miss budget before/after the B1 edit and on all intact cores.
Default verification reads integer receipts only. --generate derives them from smaller masks.
"""
import sys,json
from pathlib import Path
from fractions import Fraction
from ramsey_three_seven_stem_transfer import inds
from ramsey_b1_bridge_budget import weights

base=Path(__file__).parent
cores=json.loads((base/'ramsey_bound_six_four_arms.json').read_text())['cores'];p=base/'ramsey_three_seven_shared_budget.json'
generate='--generate' in sys.argv; records={} if generate else json.loads(p.read_text())
for name in [*cores,'B1_open_0_4_omit_15']:
    N=cores.get(name,cores['B1'])['masks'][:];V=(1<<17)-1;edit=name not in cores
    if edit:N[0]^=16;N[4]^=1;V^=1<<15
    T=inds(N,V);five={t for t in T if t.bit_count()==5};F=[s for s in T if not any(s!=u and s&u==s for u in T)]
    if generate:records[name]=weights(F,sorted(five))
    z={int(key):v for key,v in records[name].items()};assert set(z)<=five and all(type(v)==int and v>0 for v in z.values())
    c=min(sum(w for t,w in z.items() if not s&t) for s in F);W=sum(z.values());assert c>0 and W<(6 if edit else 5)*c
    if edit:
        arms=[sum(1<<i for i in arm) for arm in [(0,3,4,9,11),(0,1,2,5,6),(3,4,7,8,14),(1,3,5,8,16),(2,4,10,12)]]
        assert all(s in T for s in arms) and max(t.bit_count() for t in T)==5 and all(t.bit_count()+sum(not t&s for s in arms)<=6 for t in T)
    print(name,Fraction(W,c),'arm upper bound',W//c)
if generate:p.write_text(json.dumps(records,indent=2)+'\n')
