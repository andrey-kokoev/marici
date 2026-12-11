"""Generate proposed marked chains using the current route-specific writers."""
from check_square_source_growth import complementing_turn, spoke_layer
from check_flag_square_entry import extend_source
from ramsey_forward_constructor import initial_pair, shared_square, two_arm_step


def propose_chain(via=(4, 4)):
    if via not in ((4, 4), (3, 5)):
        raise ValueError('unsupported experimental route')
    seed, _ = two_arm_step(initial_pair())
    yield (3, 3), seed
    eight, corners, spokes = shared_square(seed, (0, 1))
    yield (3, 4), eight
    source = (complementing_turn(eight, corners, spokes)[0] if via == (4, 4)
              else spoke_layer(eight, corners, spokes))
    yield via, source
    _, matrix, _ = extend_source(source, set(range(len(seed))), set(range(len(eight))), via)
    n = 1 + max(j for _, j in matrix)
    yield (4, 5), [{j for j in range(n) if i != j and matrix[min(i, j), max(i, j)]}
                   for i in range(n)]


if __name__ == '__main__':
    from marked_chain_formal import verify_chain
    for route in ((4, 4), (3, 5)):
        print(route, verify_chain(propose_chain(route)))
