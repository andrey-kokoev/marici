"""Exact native-manifest replay under explicitly different information contracts.

This samples original coefficients, not arbitrary encodings. No optimization.
Hermitian-only contracts intentionally do not impose positivity/idempotence.
Independent-local contracts intentionally do not impose [L,G]=0.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
from check_proton_three_arrow_determination import (
    ROOT, LABELS, ZERO, ONE, compose, rotation, transpose, mm,
    zmm, zreal, zconj, zscale, recover_projector,
)
from check_twelve_triangle_positive_geometry import POINTS, mean, OMEGA, zmul, zmv, projector


def frames():
    group = {(0, 1, 2, 3)}
    todo = list(group)
    while todo:
        p = todo.pop()
        for g in ((1, 2, 0, 3), (3, 0, 2, 1)):
            q = compose(g, p)
            if q not in group:
                group.add(q)
                todo.append(q)
    return [(LABELS[p[0]] + LABELS[p[1]], rotation(p)) for p in sorted(group)]


SEED_POSITIONS = {
    'rank_one': [(0, 0), (1, 0), (2, 0)],
    'rank_one_known_pivot': [(1, 0), (2, 0)],
    'hermitian_trace_one': [(0, 0), (1, 1), (0, 1), (0, 2), (1, 2)],
    'arbitrary_complex': [(i, j) for i in range(3) for j in range(3)],
}


def decode(values, kind):
    if kind in ('rank_one', 'rank_one_known_pivot'):
        pivot = values[(0, 0)] if kind == 'rank_one' else (F(1, 15), F(0))
        return recover_projector((pivot, values[(1, 0)], values[(2, 0)]))
    if kind == 'hermitian_trace_one':
        out = [[ZERO for j in range(3)] for i in range(3)]
        out[0][0], out[1][1] = values[(0, 0)], values[(1, 1)]
        assert out[0][0][1] == out[1][1][1] == 0
        out[2][2] = (1 - out[0][0][0] - out[1][1][0], F(0))
        for i, j in ((0, 1), (0, 2), (1, 2)):
            out[i][j] = values[(i, j)]
            out[j][i] = zconj(out[i][j])
        return tuple(tuple(row) for row in out)
    return tuple(tuple(values[(i, j)] for j in range(3)) for i in range(3))


def build(local, transports):
    # Receives decoded local matrices and fixed geometry, never the archive.
    arrows = {}
    for g, R in transports:
        for h, S in transports:
            G = zreal(tuple(tuple(x / 12 for x in row)
                            for row in mm(R, transpose(S))))
            N = zmm(G, local[h])  # N=GL, with block-diagonal L.
            blocks = [('local', 'aligned', G), ('aligned', 'raw', N)]
            if g == h:
                blocks.append(('raw', 'local', local[g]))
            for source, target, block in blocks:
                for i in range(3):
                    for j in range(3):
                        if block[i][j] != ZERO:
                            key = ((source, h, 'xyz'[j]), (target, g, 'xyz'[i]))
                            assert key not in arrows
                            arrows[key] = block[i][j]
    return arrows


def main():
    path = ROOT / 'research/nima/results/twelve-triangle-1836-arrows.json'
    raw = path.read_bytes()
    archive = {(tuple(a['source']), tuple(a['target'])):
               (F(a['weight_real']), F(a['weight_imag_sqrt3'])) for a in json.loads(raw)}
    transports = frames()
    reports = []
    for shared in (True, False):
        for kind in SEED_POSITIONS:
            if not shared and kind == 'rank_one_known_pivot':
                continue  # Pivot positions change under transports.
            requested = ['AB'] if shared else [name for name, R in transports]
            samples = {}
            for name in requested:
                samples[name] = {(i, j): archive[(('raw', name, 'xyz'[j]),
                                                  ('local', name, 'xyz'[i]))]
                                 for i, j in SEED_POSITIONS[kind]}
            decoded = {name: decode(values, kind) for name, values in samples.items()}
            if shared:
                P = decoded['AB']
                local = {name: zmm(zmm(zreal(R), P), zreal(transpose(R)))
                         for name, R in transports}
            else:
                local = decoded
            rebuilt = build(local, transports)
            assert rebuilt == archive
            reports.append({'shared_transport': shared, 'local_rule': kind,
                            'sampled_original_coefficients': sum(map(len, samples.values())),
                            'all_1836_endpoints_and_coefficients_match': True})
    # A stronger prior: the original cyclic eigenline is explicitly supplied.
    X = transpose((mean([POINTS[k] for k in 'ABC']), POINTS['A'], POINTS['B']))
    P = projector(zmv(X, (ONE, OMEGA, zmul(OMEGA, OMEGA))))
    local = {name: zmm(zmm(zreal(R), P), zreal(transpose(R)))
             for name, R in transports}
    assert build(local, transports) == archive
    reports.insert(0, {'shared_transport': True, 'local_rule': 'supplied_cyclic_eigenline_rule',
                      'sampled_original_coefficients': 0,
                      'all_1836_endpoints_and_coefficients_match': True})
    # A fixed algebraic hostile: local projectors alone do not imply commutation.
    hostile = dict(local)
    signs = (1, 1, -1)
    hostile['AB'] = tuple(tuple(zscale(P[i][j], signs[i] * signs[j])
                               for j in range(3)) for i in range(3))
    assert zmm(hostile['AB'], hostile['AB']) == hostile['AB']
    commutator_nonzero = False
    for g, R in transports:
        for h, S in transports:
            G = zreal(tuple(tuple(x / 12 for x in row)
                            for row in mm(R, transpose(S))))
            if zmm(G, hostile[h]) != zmm(hostile[g], G):
                commutator_nonzero = True
    assert commutator_nonzero
    print(json.dumps({'manifest_sha256': hashlib.sha256(raw).hexdigest(),
                      'contracts_replayed': reports,
                      'independent_local_hostile_breaks_commutation': True,
                      'all_checks_passed': True}, indent=2))


if __name__ == '__main__':
    main()
