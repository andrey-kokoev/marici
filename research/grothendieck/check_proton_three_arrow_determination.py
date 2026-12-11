"""Exact reconstruction from three ORIGINAL coefficient arrows.

Fixed rules: tetrahedral labelled transports, three stage types, and a freely
chosen full-support rank-one Hermitian local projector. The cyclic eigenline
rule is NOT supplied to the reconstruction. No optimization or graph search.
The full manifest is used only to extract the three seed values and compare
against the independently reconstructed network. Shared artifacts are read-only.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'research/nima/checkers'))
from check_twelve_triangle_positive_geometry import (
    LABELS, ONE, ZERO, compose, rotation, transpose, mm,
    zmm, zreal, zmul, zconj, zscale,
)


def recover_projector(column, pivot=0):
    p = column[pivot]
    assert p[1] == 0 and p[0] > 0
    return tuple(tuple(zscale(zmul(x, zconj(y)), 1 / p[0])
                       for y in column) for x in column)


def validate(P):
    assert zmm(P, P) == P
    assert all(P[i][j] == zconj(P[j][i]) for i in range(3) for j in range(3))
    assert sum(P[i][i][0] for i in range(3)) == 1
    assert all(P[i][i][1] == 0 for i in range(3))
    assert all(z != ZERO for row in P for z in row)
    # Rank one follows also from the nonzero column factorization.
    assert recover_projector(tuple(P[i][0] for i in range(3))) == P


def reconstruct(column):
    # This function receives only the three seed coefficients, not the manifest.
    P = recover_projector(column)
    validate(P)
    group = {(0, 1, 2, 3)}
    todo = list(group)
    while todo:
        p = todo.pop()
        for g in ((1, 2, 0, 3), (3, 0, 2, 1)):
            q = compose(g, p)
            if q not in group:
                group.add(q)
                todo.append(q)
    assert len(group) == 12
    frames = [(LABELS[p[0]] + LABELS[p[1]], rotation(p)) for p in sorted(group)]
    assert len({name for name, R in frames}) == 12
    assert all(sum(x != 0 for x in row) == 1
               for name, R in frames for row in R)
    arrows = {}
    counts = {'L': 0, 'G': 0, 'N': 0}

    def add(stage, source, target, g, h, block):
        for i in range(3):
            for j in range(3):
                value = block[i][j]
                if value != ZERO:
                    key = ((source, h, 'xyz'[j]), (target, g, 'xyz'[i]))
                    assert key not in arrows
                    arrows[key] = value
                    counts[stage] += 1

    for g, R in frames:
        for h, S in frames:
            transported = zmm(zmm(zreal(R), P), zreal(transpose(S)))
            if g == h:
                add('L', 'raw', 'local', g, h, transported)
            alignment = zreal(tuple(tuple(x / 12 for x in row)
                                    for row in mm(R, transpose(S))))
            add('G', 'local', 'aligned', g, h, alignment)
            feedback = tuple(tuple(zscale(x, F(1, 12)) for x in row)
                             for row in transported)
            add('N', 'aligned', 'raw', g, h, feedback)
    return P, arrows, counts


def rival_for_two_entries(P, observed):
    # Explicit algebraic counterexample for each choice of at most two entries.
    edges = {frozenset((i, j)) for i, j in observed if i != j}
    if len(edges) == 2:
        # Distinct off-diagonal edges on three axes have one common endpoint.
        a = next(iter(set.intersection(*(set(e) for e in edges))))
        column = [P[i][a] for i in range(3)]
        column[a] = (1 - P[a][a][0], F(0))
        Q = recover_projector(column, a)
    else:
        # Rephase an axis outside the observed off-diagonal edge, if any.
        a = next(i for i in range(3) if not edges or i not in next(iter(edges)))
        signs = [-1 if i == a else 1 for i in range(3)]
        Q = tuple(tuple(zscale(P[i][j], signs[i] * signs[j])
                        for j in range(3)) for i in range(3))
    validate(Q)
    assert Q != P
    assert all(Q[i][j] == P[i][j] for i, j in observed)
    return Q


def main():
    path = ROOT / 'research/nima/results/twelve-triangle-1836-arrows.json'
    raw = path.read_bytes()
    rows = json.loads(raw)
    archive = {(tuple(row['source']), tuple(row['target'])):
               (F(row['weight_real']), F(row['weight_imag_sqrt3'])) for row in rows}
    assert len(archive) == len(rows) == 1836
    keys = [(('raw', 'AB', 'x'), ('local', 'AB', axis)) for axis in 'xyz']
    column = tuple(archive[key] for key in keys)
    P, rebuilt, counts = reconstruct(column)
    assert rebuilt == archive
    assert counts == {'L': 108, 'G': 432, 'N': 1296}
    entries = [(i, j) for i in range(3) for j in range(3)]
    assert all(P[i][i][0] != F(1, 2) for i in range(3))
    # These are a fixed algebraic audit, not a seed-minimization search.
    for observed in [(e,) for e in entries] + list(combinations(entries, 2)):
        rival_for_two_entries(P, observed)
    report = {
        'contract': 'fixed tetrahedral transports; free full-support rank-one local projector',
        'manifest_sha256': hashlib.sha256(raw).hexdigest(),
        'seed': [{'source': key[0], 'target': key[1],
                  'weight_real': str(value[0]), 'weight_imag_sqrt3': str(value[1])}
                 for key, value in zip(keys, column)],
        'exact_manifest_match': True,
        'stage_supports': counts,
        'reconstructed_arrows': len(rebuilt),
        'one_entry_rivals_checked': 9,
        'two_entry_rivals_checked': 36,
        'minimum_coefficient_seed_under_contract': 3,
        'scope': 'not a smaller execution network, Ramsey number, or bit-complexity minimum',
    }
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
