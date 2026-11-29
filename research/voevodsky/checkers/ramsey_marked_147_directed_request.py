"""Bounded typed-port experiment; Boolean results are only terminal resolutions. A color-to-address-type axiom is an optional diagnostic, not an Excel fact."""
from dataclasses import dataclass
from itertools import product
from pathlib import Path
import json
D=Path(__file__).resolve().parents[1]/'results'
@dataclass(frozen=True)
class Ref:
    col:int
    def negate_from(self,requester):
        assert requester.col==2 and self.col in (4,5)
        return lambda realization: False if realization[self.col][0]=='N' else realization[self.col][1]

def run():
    prev=json.loads((D/'ramsey_marked_147_partners.json').read_text());corners=next(x for x in prev['charts']['147']['squares'] if x[:2]==[[1,5,7],[2,4,7]]);rows=[(1,4,7),*map(tuple,corners)];roles={};
    for row in rows:
        u,=[i for i in [1,2] if i not in row];v,=[i for i in [4,5] if i in row];roles[''.join(map(str,row))]=dict(typed_B=u,typed_RorN=v,fixed_2_to_4_typed=(u,v)==(2,4),fixed_2_to_5_typed=(u,v)==(2,5))
    assert {(v['typed_B'],v['typed_RorN']) for v in roles.values()}==set(product((1,2),(4,5)));refs={i:Ref(i) for i in [1,2,4,5]};query={i:refs[i].negate_from(refs[2]) for i in [4,5]};ports={};table=[];options=(('N',None),('R',False),('R',True));
    for v,w in product(options,repeat=2):
        state={4:v,5:w};terminal={j:query[j](state) for j in (4,5)};table.append(dict(at4=v,at5=w,replies=terminal));assert (terminal[4]!=terminal[5])==((v==options[2])!=(w==options[2]))
    for mode,r in prev['conditional_transports'].items():
        # The old R@1 is a marked participant, not slot number two after reversing the presentation. Carry its identity through X.
        routes={}
        for name in ('Y','XY','YX'):
            slots=r[name]['marks'];recipient=slots[0 if 'X' in name else 1][0];routes[name]=dict(requester=2,recipient=recipient,operation='negation',ordered_marks=slots);assert recipient==r['Y']['marks'][1][0]
        ports[mode]=routes
    assert [ports[k]['Y']['recipient'] for k in ['0','1']]==[4,5];assert sum(t['replies'][4]!=t['replies'][5] for t in table)==4
    out=dict(source='session 01a05810-d01e-796d-9628-5f79ec531176 lines 164088, 164091, 164104, 164177-180',scope='Separate realizations, not sequential requests. No positive evaluator for N. Cell ports and their displayed color types are hypotheses.',conditional_routes=ports,local_response_classes=table,square_type_control=roles,limits='Physical 2->4 remains 2->4 under either mere change of listing. A logical Y(1) request reaches different physical recipients. Neither the caller/callee binding nor the R/N realization follows from the square.');(D/'ramsey_marked_147_directed_request.json').write_text(json.dumps(out,indent=1)+'\n');print(roles);print({k:[v[x]['recipient'] for x in ('Y','XY','YX')] for k,v in ports.items()})
if __name__=='__main__':run()
