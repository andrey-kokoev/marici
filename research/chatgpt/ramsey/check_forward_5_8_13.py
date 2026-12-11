"""Check forward stages and, separately, an order-13 reachability certificate."""
from itertools import combinations
from ramsey_forward_constructor import forward_stages, stage_count


def block(g, n):
    return tuple(tuple(j in g[i] for j in range(n)) for i in range(n))


def check(g, k):
    for size, forbidden in ((3, True), (k, False)):
        for group in combinations(range(len(g)), size):
            assert any((j in g[i]) != forbidden for i, j in combinations(group, 2))


def test_forward_chain():
    pair, five, eight = forward_stages(3, 4, 2)
    for k in (2, 3, 4):
        stages = list(forward_stages(3, k, 2))
        assert len(stages) - 1 == stage_count(3, k, 2) == k - 2
        assert stages == [pair, five, eight][:k-1]
    for target in ((3, 5, 2), (4, 4, 2)):
        assert stage_count(*target) == 3
        try:
            next(forward_stages(*target))
        except NotImplementedError:
            pass
        else:
            raise AssertionError(f'unsupported construction accepted: {target}')
    assert [len(g) for g in (pair, five, eight)] == [2, 5, 8]
    assert block(pair, 2) == block(five, 2)
    assert block(five, 5) == block(eight, 5)
    check(five, 3)
    check(eight, 4)
    assert {(i,j) for j in range(5,8) for i in range(j) if j in eight[i]} == {
        (0,6),(2,6),(5,6),(3,7),(5,7)}

    # Verification only. This mapping is not supplied to the forward constructor.
    labels = (0, 1, 7, 8, 6, 4, 12, 3, 2, 5, 9, 10, 11)
    host = [{j for j, y in enumerate(labels) if (x-y) % 13 in (1, 5, 8, 12)}
            for x in labels]
    assert block(eight, 8) == block(host, 8)
    check(host, 5)


if __name__ == '__main__':
    test_forward_chain()
    print('Forward construction: 2 -> 5 -> 8. Separate embedding certificate: 8 in 13.')
