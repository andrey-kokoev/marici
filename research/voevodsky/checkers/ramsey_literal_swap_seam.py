"""Diagnostic only: transfer the fixed-column/tail-swap at displayed rows 16/21 to the previously named seam by identical column labels. No matching to fillings."""
from pathlib import Path
import json
from ramsey_sheet_pair_source_control import ANCHORS
T=Path(__file__).resolve().parents[1]/'results'

def run():
    seam=json.loads((T/'ramsey_sheet_named_seam.json').read_text());fixed=seam['common_columns'];assert fixed==[2,4]
    records={16:'B R B R B B RB BR',21:'B R B R B B BR RB'}
    required=[]
    for r,line in records.items():
        cells=line.split();assert [i for i,c in enumerate(cells,1) if c=='R']==fixed
        assert {i for i,c in enumerate(cells,1) if len(c)==2}=={7,8}
        # Both stationary red positions are shared by the two readings. Take their union of DISTINCT triples, not four rows.
        for k in (0,1):
            q=tuple(i for i,c in enumerate(cells,1) if c[k if len(c)==2 else 0]=='R');required.append(q)
    required=set(required);assert required=={(2,4,7),(2,4,8)};tips={ANCHORS[q[-1]-1] for q in required};summary=[]
    for t in seam['minimum_filling_links']:
        linksites=set(sum(t['edges'],[]));visible={v for q in t['boundary_triangles'] for v in q if v not in seam['common_labels']};summary.append(dict(fillings=t['fillings'],link=t['edges'],present_tips=sorted(tips&linksites),exposed_tips=sorted(tips&visible)))
    return dict(transcript_line=160171,displayed_records=records,source_triples=sorted(required),tip_labels=sorted(tips),profiles=summary,both_present=sum(t['fillings'] for t in summary if set(t['present_tips'])==tips),both_exposed=sum(t['fillings'] for t in summary if set(t['exposed_tips'])==tips),exposed_counts={v:sum(t['fillings'] for t in summary if v in t['exposed_tips']) for v in sorted(tips)})
if __name__=='__main__':
    result=run();(T/'ramsey_literal_swap_seam.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
