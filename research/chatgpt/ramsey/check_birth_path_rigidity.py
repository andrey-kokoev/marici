"""Separate inherited-pair constraints from the final two boundary links."""
from itertools import combinations
from check_birth_path_capacity import fixed, extension_capacity


def check():
    pairs, vertices, full = {}, set(), []
    def visit(q, es):
        if len(q) == 1:
            vertices.add(q[0])
        if len(q) == 2:
            pairs.setdefault(q, set()).add(es[1][0])
        if len(q) == 5:
            full.append((q, es))
    assert extension_capacity(fixed, visit) == 5
    assert all(a != b for a,b in pairs)
    faces = [()]
    for _ in range(5):
        faces = [q+(v,) for q in faces for v in sorted(vertices)
                 if all(a<v and (a,v) in pairs for a in q)]
    tips = (430,857)
    inner = (1234,1573)
    def face(center):
        return tuple(sorted((*tips, *inner, center)))
    assert set(faces) == {face(31), face(1055)}
    assert 31 ^ 1055 == 1 << 10  # the hub alone
    for center in (31,1055):
        reds = {frozenset(p) for p in ((*zip(tips, inner), (inner[0], center), (inner[1], center)))}
        for p in combinations(face(center),2):
            assert pairs[p] == ({0,1} if p == inner else {int(frozenset(p) in reds)})
    assert len(full) == 1 and full[0][0] == face(1055)
    print('two pair-compatible faces; one legal colored completion')


if __name__ == '__main__':
    check()
