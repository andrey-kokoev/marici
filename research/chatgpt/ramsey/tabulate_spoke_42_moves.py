"""Compare a saved search path with the actual spoke writer, not a replay
of a chosen order-30 example. Numeric labels after the fork are local."""
from pathlib import Path
import json
from check_55_recursive_common_misses import run

def tabulate():
    root=Path(__file__).resolve().parent;receipt=json.loads((root/'seed_ring42_path.json').read_text());rows=receipt['first_contacts_per_row'];coords=receipt['ring_coordinates_in_write_order'];g=run((3,5),False)
    text=['# Moves of the spoke writer and the path to 42','', 'Vertex labels start at 0. Order after a write is the new label plus one. A list gives all first links to older vertices; every other link is second. Lists in the two columns use the same vertex identities only through vertex 13. The ring coordinate is not a birth label.','', '| New vertex | Ring coordinate on path to 42 | First contacts: path to 42 | First contacts: spoke writer |','|---:|---:|---|---|']
    fmt=lambda t:'`'+(','.join(map(str,t)) or '∅')+'`';fork=None
    for i,r in enumerate(rows):
        if i<len(g):
            rule=sorted(g[i]&set(range(i)));val=fmt(rule)
            if rule!=r and fork is None:fork=i
        else:val=('Choose a guard-admissible cost-six row.' if i==28 else 'A cost-seven companion with second mutual link.' if i==29 else 'No single prescribed write.')
        text.append(f'| {i} | {coords[i]} | {fmt(r)} | {val} |')
    assert fork==14;text+=['','## Test for a mere change of order','','Keep vertices 0–13 fixed. Compare each historical boundary row with every remaining vertex of the 42-witness, using only contacts to that prefix.','', '| Boundary row | First contacts on 0–13 | Matching vertices in the remainder of the 42-witness |','|---:|---|---|']
    for i in (14,15,16):
        q=g[i]&set(range(14));match=[j for j in range(14,42) if set(rows[j])&set(range(14))==q];assert not match;text.append(f'| {i} | {fmt(sorted(q))} | None |')
    (root/'spoke_42_move_comparison.md').write_text('\n'.join(text)+'\n',encoding='utf-8')
if __name__=='__main__':tabulate()
