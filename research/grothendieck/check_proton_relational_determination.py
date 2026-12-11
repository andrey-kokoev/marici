"""Reconstruct the native network with NO geometric coordinates or rotations.

Given: intrinsic typed port names; twelve three-port groups; monomial unitary
alignment relations U with U_gh U_hk=U_gk, U_gg=I; G_gh=U_gh/12;
rank-one Hermitian local selections commuting with G; N=GL.
Samples: 33 original G arrows on a rooted star plus one local column (3).
The star is an internal reference choice, not an external frame.
Only Fraction and standard-library file/data tools are used.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json

ZERO = (F(0), F(0))
ONE = (F(1), F(0))
I = tuple(tuple(ONE if i == j else ZERO for j in range(3)) for i in range(3))


def mul(x, y):
    return (x[0]*y[0]-3*x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def scale(x, a):
    return (a*x[0], a*x[1])


def conj(x):
    return (x[0], -x[1])


def adj(A):
    return tuple(tuple(conj(A[j][i]) for j in range(3)) for i in range(3))


def mm(A, B):
    def entry(i, j):
        terms = [mul(A[i][k], B[k][j]) for k in range(3)]
        return (sum(t[0] for t in terms), sum(t[1] for t in terms))
    return tuple(tuple(entry(i, j) for j in range(3)) for i in range(3))


def reconstruct(groups, anchor, selected):
    # No access to archive, geometric coordinates, or a group-action library.
    transport = {g: [[ZERO for j in range(3)] for i in range(3)]
                 for g in groups if g != anchor}
    column = [None]*3
    for (source, target), value in selected.items():
        if source[0] == 'local':
            assert source[1] == anchor and target[0] == 'aligned'
            assert target[1] != anchor
            transport[target[1]]['xyz'.index(target[2])]['xyz'.index(source[2])] = scale(value, 12)
        else:
            assert source == ('raw', anchor, 'x')
            assert target[:2] == ('local', anchor)
            column['xyz'.index(target[2])] = value
    assert len(selected) == 36 and all(z is not None for z in column)
    transport = {g: tuple(tuple(row) for row in A) for g, A in transport.items()}
    transport[anchor] = I
    for U in transport.values():
        assert mm(U, adj(U)) == I
        assert all(sum(z != ZERO for z in row) == 1 for row in U)
    p = column[0]
    assert p[1] == 0 and p[0] > 0
    P = tuple(tuple(scale(mul(x, conj(y)), 1/p[0]) for y in column) for x in column)
    assert mm(P, P) == P and adj(P) == P
    assert sum(P[i][i][0] for i in range(3)) == 1
    rebuilt = {}
    for g in groups:
        Ug = transport[g]
        for h in groups:
            Uh = adj(transport[h])
            Ugh = mm(Ug, Uh)
            return_block = mm(mm(Ug, P), Uh)
            stages = [('local', 'aligned', tuple(tuple(scale(z, F(1, 12)) for z in row) for row in Ugh)),
                      ('aligned', 'raw', tuple(tuple(scale(z, F(1, 12)) for z in row) for row in return_block))]
            if g == h:
                stages.append(('raw', 'local', return_block))
            for source_stage, target_stage, block in stages:
                for i in range(3):
                    for j in range(3):
                        if block[i][j] != ZERO:
                            key = ((source_stage, h, 'xyz'[j]), (target_stage, g, 'xyz'[i]))
                            assert key not in rebuilt
                            rebuilt[key] = block[i][j]
    return rebuilt


def main():
    root = Path(__file__).resolve().parents[2]
    path = root / 'research/nima/results/twelve-triangle-1836-arrows.json'
    raw = path.read_bytes()
    archive = {(tuple(a['source']), tuple(a['target'])):
               (F(a['weight_real']), F(a['weight_imag_sqrt3'])) for a in json.loads(raw)}
    # Port names are supplied carrier metadata, not coefficient relations.
    groups = sorted({source[1] for source, target in archive})
    assert len(groups) == 12 and len(archive) == 1836
    results = []
    for anchor in groups:
        selected = {key: value for key, value in archive.items()
                    if (key[0][0] == 'local' and key[0][1] == anchor
                        and key[1][0] == 'aligned' and key[1][1] != anchor)
                    or (key[0] == ('raw', anchor, 'x') and key[1][:2] == ('local', anchor))}
        assert sum(key[0][0] == 'local' for key in selected) == 33
        rebuilt = reconstruct(groups, anchor, selected)
        assert rebuilt == archive
        results.append({'internal_reference_group': anchor, 'seed_arrows': len(selected),
                        'exact_1836_arrow_match': True})
    print(json.dumps({'manifest_sha256': hashlib.sha256(raw).hexdigest(),
                      'geometric_coordinates_or_rotations_supplied': False,
                      'relational_laws_supplied': True,
                      'spanning_star_alignment_arrows': 33,
                      'local_selection_arrows': 3,
                      'sufficient_seed_size': 36,
                      'minimality_claimed': False,
                      'reference_checks': results,
                      'all_checks_passed': True}, indent=2))


if __name__ == '__main__':
    main()
