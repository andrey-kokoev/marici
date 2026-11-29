"""Which terminal response alphabets permit a nonconstant order-blind OR? Query immutable participant refs on the SAME completed realization, not two edited nets. Scope: crossed readout selects two local probes, not unestablished reverse-request semantics."""
from itertools import combinations,product
from pathlib import Path
from dataclasses import dataclass
import json
D=Path(__file__).resolve().parents[1]/'results'
@dataclass(frozen=True)
class Ref:
    name:str

def red_absence(requester,recipient):
    # N declines; colored red returns its attempted-to-be-negated payload. Counting an affirmative reply as red-minus is the model assumption.
    def reply(full):
        assert (requester,recipient) in full['direct'];return False if recipient in full['neutral'] else full['red_payload'][(requester,recipient)]
    return lambda full:not reply(full)
def blue_absence(ref):return lambda full:ref not in full['blue_positive']
def read(red,blue):
    def observe(full):
        a,b=red(full),blue(full);return (a,b,a or b)
    return observe

def run():
    row=json.loads((D/'ramsey_marked_cross_signed_or.json').read_text())['runs'][2]['example']['4'];assert row['pairs']==[[['R',1],['B',3]],[['R',2],['B',1]]];b0,r0,b1,r1=map(Ref,['B1','R1','B3','R2']);links=((b0,r0),(b1,r1));a,c=[red_absence(*link) for link in links];b,d=map(blue_absence,[b0,b1]);xy,yx=read(a,d),read(c,b);full=dict(direct=links,neutral={r0},red_payload={links[1]:True},blue_positive={b0});w=[xy(full),yx(full)];assert w==[(True,True,True),(False,False,False)]
    # All local truth profiles are terminal outputs, not free signs assigned to cells. Classification explicitly assumes a shared alphabet and support for every ordered pair of its profiles.
    states=list(product((False,True),repeat=2));tables=[]
    for n in range(1,5):
        for S in combinations(states,n):
            vals=[(u[0] or v[1],v[0] or u[1]) for u,v in product(S,repeat=2)];invariant=all(l==r for l,r in vals);vary=len({x for t in vals for x in t})>1;tables.append(dict(domain=S,invariant=invariant,nonconstant=vary))
    only=[t['domain'] for t in tables if t['invariant'] and t['nonconstant']];assert only==[((False,False),(True,True))];out=dict(fixed_square=row['start'],direct_links=[(u.name,v.name) for u,v in links],bindings={'R1':'N, declines negation','R2':'R, returns affirmative payload','B1':'positive evidence present','B3':'positive evidence absent'},endpoint_reads={'XY':w[0],'YX':w[1]},domains=tables,nonconstant_invariant=only,limits='Blue positive evidence is independent input in the countermodel; this is not an inference from a red negation attempt. Classification is for local independently composable encounter profiles only.');(D/'ramsey_marked_request_or_domains.json').write_text(json.dumps(out,indent=1)+'\n');print(w,only,'invariant',sum(x['invariant'] for x in tables),'of',len(tables))
if __name__=='__main__':run()
