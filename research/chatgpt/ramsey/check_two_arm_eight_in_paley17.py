"""Feasibility audit, separate from the constructor. The unique (4,4;17)
graph up to isomorphism is Paley(17); see McKay's Ramsey Graphs catalogue.
"""
from ramsey_forward_constructor import initial_pair, two_arm_step


def normalized_prefix_counts():
    five, _ = two_arm_step(initial_pair())
    source, _ = two_arm_step(five)  # historical two-arm eight, not forward_stages
    squares = {x*x % 17 for x in range(1, 17)}
    # The old 0--1 is first-class. Translation and division by its square
    # difference send any possible image of this ordered edge to (0,1).
    assert 1 in source[0]
    prefixes = [(0, 1)]
    counts = [1]
    for i in range(2, len(source)):
        prefixes = [p + (x,) for p in prefixes for x in range(17)
                    if x not in p and all((((x-y) % 17 in squares) == (j in source[i]))
                                          for j, y in enumerate(p))]
        counts.append(len(prefixes))
    return counts


if __name__ == '__main__':
    counts = normalized_prefix_counts()
    assert counts == [1, 4, 10, 20, 10, 4, 0]
    print(counts)
