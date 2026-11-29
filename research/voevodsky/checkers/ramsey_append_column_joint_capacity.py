"""Exact joint capacity of distinct new 8->9 triples on a red nine-column path. Ports are blue to one another; each has exactly its row's three red contacts."""
import json
from pathlib import Path
from collections import Counter
from ramsey_append_column_pair_veto import triples


def run():
    rows=sorted(triples(9)-triples(8)); masks=[sum(1<<(x-1) for x in r) for r in rows]
    # For each blue path subset I, extend it by EVERY chosen port blue to all of I.
    constraints=[(i,i.bit_count(),sum(1<<j for j,m in enumerate(masks) if not i&m))
                 for i in range(1<<9) if not i&(i<<1)]
    def clique(s):return max((k+(s&allowed).bit_count(),i) for i,k,allowed in constraints)
    hist=Counter(); best=-1; witness=None;bad=None
    for s in range(1<<len(rows)):
        size=s.bit_count();alpha,i=clique(s)
        if alpha<=8:
            hist[size]+=1
            if size>best:best=size;witness=(s,alpha)
        elif size==7 and bad is None:bad=(s,i,alpha)
    def selected(s):return [r for j,r in enumerate(rows) if s&(1<<j)]
    s,i,a=bad
    return dict(legal_by_size=dict(sorted(hist.items())),maximum=best,max_example=selected(witness[0]),example_blue_clique_number=witness[1],illegal_seven=selected(s),blue_witness_columns=[j+1 for j in range(9) if i&(1<<j)],blue_witness_rows=[r for r in selected(s) if all(not i&(1<<(j-1)) for j in r)],bad_blue_clique_number=a)
if __name__=='__main__':
    result=run(); print(result);(Path(__file__).resolve().parents[1]/'results/ramsey_append_column_joint_capacity.json').write_text(json.dumps(result,indent=2)+'\n')
