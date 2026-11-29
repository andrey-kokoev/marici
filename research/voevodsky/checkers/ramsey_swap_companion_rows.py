"""Reconstruct candidate exchange cells without reading a filling. Test a retrospective rule; the column transport and the rule are hypotheses."""
from pathlib import Path
import json
from ramsey_sheet_pair_source_control import ANCHORS, CODE, red


def predict():
    seam = {ANCHORS[i-1] for i in (2, 4)}
    tips = [ANCHORS[i-1] for i in (7, 8)]
    rows = {v: {a for a in ANCHORS if red(v, a)}
            for v in range(1, ord(CODE[0])-62) if v not in ANCHORS}
    # Use only seam rows that contain neither alternative tip.
    witnesses = {v: s-seam for v, s in rows.items() if seam <= s and s.isdisjoint(tips)}
    candidates = set.union(*witnesses.values())
    cells, evidence = {}, {}
    for tip in tips:
        pairs = {c: [v for v,s in rows.items() if {tip,c} <= s] for c in sorted(candidates)}
        choices = [c for c, hits in pairs.items() if hits]
        assert len(choices) == 1
        cells[tip] = sorted(seam | {tip,choices[0]})
        evidence[tip] = pairs
    return dict(candidate_rows={v:sorted(s) for v,s in witnesses.items()}, pair_evidence=evidence, cells=cells)

if __name__ == '__main__':
    result = predict()
    dest = Path(__file__).resolve().parents[1]/'results'
    # Compare only after the cells have been computed.
    move = json.loads((dest/'ramsey_literal_swap_boundary_move.json').read_text())
    assert [result['cells'][23]] == move['added_tetrahedra']
    assert [result['cells'][27]] == move['removed_tetrahedra']
    (dest/'ramsey_swap_companion_rows.json').write_text(json.dumps(result,indent=2)+'\n'); print(result)
