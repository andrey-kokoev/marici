"""Necessary cell-incidence tests, not a search over geometric embeddings. Rows and anchors are distinct vertices; only red contacts are edges."""
import json
from pathlib import Path
from ramsey_sheet_pair_source_control import ANCHORS, CODE, red
from ramsey_sheet_red_rectangles import run
from ramsey_closed_square_subsets import main as surfaces


def connected_without(edges,cut):
    start,end=cut; seen={start}; todo=[start]
    while todo:
        v=todo.pop()
        for edge in edges:
            if edge==cut or v not in edge:continue
            w=edge[1] if v==edge[0] else edge[0]
            if w not in seen:seen.add(w);todo.append(w)
    return end in seen


def main():
    all_faces={tuple(f) for f in run()['squares']}; shells=surfaces()['connected_closed']
    usable={tuple(f) for shell in shells for f in shell['faces']}; edges={(v,a) for v in range(1,ord(CODE[0])-62) if v not in ANCHORS for a in ANCHORS if red(v,a)}
    bridges=sorted(e for e in edges if not connected_without(edges,e));return dict(edges=len(edges),bridges=bridges,contacts_in_cell_boundaries=sorted({(v,a) for s in shells for v in s['rows'] for a in s['anchors']}),squares_in_a_possible_cell_boundary=len(usable),squares_in_no_cell_boundary=sorted(all_faces-usable))
if __name__=='__main__':
    result=main();print(result);(Path(__file__).resolve().parents[1]/'results/ramsey_square_filler_obstructions.json').write_text(json.dumps(result,indent=2)+'\n')
