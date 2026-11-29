"""One-deletion test on immutable refs; two symmetric realization domains. Rejecting a realization is not a negative response in that realization."""
from dataclasses import dataclass
from itertools import product
from pathlib import Path
import json
D=Path(__file__).resolve().parents[1]/'results'
@dataclass(eq=False,frozen=True)
class Ref:
    name:str
@dataclass(eq=False,frozen=True)
class Request:
    sender:Ref
    recipient:Ref
    def resolve(self,net):
        assert self in net['edges'];kind,payload=net['bindings'][self.recipient];return False if kind=='N' else payload()(net)
class NoRedMinus:
    def inputs(self,net):return tuple(q for q in net['edges'])
    def __call__(self,net):return not any([q.resolve(net) for q in self.inputs(net)])

def main():
    old=json.loads((D/'ramsey_marked_147_crossed.json').read_text());refs={k:Ref(k) for k in old['slots']};p,q=[Request(refs[i],refs[j]) for i,j in old['matchings'][1]];red=NoRedMinus();swap=lambda k:(k>>1)|((k&1)<<1);domains=[]
    for allow in product((False,True),repeat=4):
        if allow[0] and allow[3] and all(allow[k]==allow[swap(k)] for k in range(4)):domains.append([i for i,v in enumerate(allow) if v]);assert domains[-1] in ([0,3],[0,1,2,3])
    assert len(domains)==2;results=[]
    # Bind the retained R2 through R returning a terminal true; the companion R1 through N.
    # Staged continuations, not constants standing in for the references. No temporal ordering is used.
    bindings={p.recipient:('R',lambda:lambda net:net['payload_for_R2']),q.recipient:('N',None)};base=dict(refs=refs,bindings=bindings,computed=red,payload_for_R2=True);full=dict(base,edges=(p,q));partial=dict(base,edges=(p,));
    for domain in domains:
        obs=[]
        for mask,net in [(3,full),(1,partial)]:
            if mask not in domain:obs.append(dict(status='inadmissible'));continue
            c=net['computed'];first,=tuple(r for r in c.inputs(net) if r.sender is refs['B1']);assert c is red and first is p and first.recipient is refs['R2'];obs.append(dict(status='admissible',input_refs=[(r.sender.name,r.recipient.name) for r in c.inputs(net)],first_terminal=first.resolve(net),no_red_minus=c(net)))
        results.append(dict(domain=domain,full=obs[0],deleted=obs[1]))
    assert results[1]['deleted']['no_red_minus']==results[1]['full']['no_red_minus']==False
    # Independent output control: deleting an active companion can change the lower result while preserving the exact first request.
    altbindings={p.recipient:('N',None),q.recipient:('R',lambda:lambda net:net['companion_payload'])};alt=[dict(net,bindings=altbindings,companion_payload=True) for net in (full,partial)];assert all(red.inputs(net)[0] is p for net in alt);assert [red(net) for net in alt]==[False,True]
    out=dict(encoding='bits 1=B1->R2, 2=B3->R1; symmetric domain includes empty and full',cases=results,output_control=[red(net) for net in alt],scope='Source formula session 01a05810-d01e-796d-9628-5f79ec531176 line 154059 reads rank-column equality only. 164088 and 164104 constrain replies and participation, not this domain. The existential negative-response aggregator is a model assumption; no native linkage imputed.');(D/'ramsey_marked_cross_companion.json').write_text(json.dumps(out,indent=1)+'\n');print(out)
if __name__=='__main__':main()
