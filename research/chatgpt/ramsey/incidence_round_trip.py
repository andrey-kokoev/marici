"""Round-trip contract for a specified incidence observer.

observe(state, witness_id) returns (live_witness_id, frozenset(records)).
Read the live mark; do not infer it from witness_id. Use stable identities,
not storage positions. Each record describes an ordered incidence and its
sign/role. A record and its reverse are separate if both are in scope.
Use immutable IDs and records. The observer must use the same scope at each
return. The move and inverse receive only their respective live states.
"""


def check_round_trip(start, witness_id, forward, reverse, observe, rounds=2,
                     *, in_original_scope=None):
    """For extensions, supply a predicate on records for the original scope."""
    if rounds < 1:
        raise ValueError('expected at least one round trip')

    def read(state):
        live, records = observe(state, witness_id)
        if live != witness_id:
            raise AssertionError(('witness changed', witness_id, live))
        return frozenset(records)

    original = read(start)
    intermediate = None
    state = start
    for n in range(1, rounds + 1):
        state = forward(state)
        current = read(state)
        if in_original_scope is not None:
            restricted = frozenset(r for r in current if in_original_scope(r))
            if restricted != original:
                raise AssertionError(('original scope', n, 'missing', original-restricted,
                                      'extra', restricted-original))
        if intermediate is None:
            intermediate = current
        elif current != intermediate:
            raise AssertionError(('intermediate', n, 'missing', intermediate-current,
                                  'extra', current-intermediate))
        state = reverse(state)
        restored = read(state)
        if restored != original:
            raise AssertionError(('return', n, 'missing', original-restored,
                                  'extra', restored-original))
    return state
