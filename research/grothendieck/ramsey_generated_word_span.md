# Grade words alone span the eight-label grade-four slice

**Result over the rationals.** On all 176 triangle-free eight-label shapes with independence number four, the restrictions of the observables generated from total mass by the two graded pullbacks span the entire dual space. This does not use destination marks. It is a statement about this slice, not a theorem for every order.

## A finite set of tests

Use word sums of the form `p I^r A^k`, where `A` sums both arrows, `p` is empty, S, or SS, and k is 0, 1, or 2 (only k=0 is needed after SS). Each is a sum of at most four unmarked graded words, so it belongs to the requested span. The [certificate](ramsey_word_basis_8_grade4.json) selects 176 tests; the parent order is specified by indices into the [layer data](ramsey_shape_layer_8_9.json). With tests as rows and parents as columns the determinant is 713 modulo 1009. Thus it is nonzero over the integers. Depth 37 suffices for this certificate; it is not asserted necessary.

## How to evaluate long tests without generating their layers

First fix the old graph after p. The r increasing labels must all miss a common old maximum independent set and have no positive pairs between them. Apply inclusion–exclusion over the old maxima, combining terms with the same union U. In a given term put F = V minus U and j(T) = number of independent subsets of F disjoint from T, with j = j(empty). The possible old supports of each early label are exactly those j sets. For each of the last k slots choose its old independent support T (or T and W). Each early label acts independently of the other early labels in choosing its old support and its edges to the late slots. Its number of choices d is:

| Late slots | d for one early label |
|---|---|
| None | j |
| One, old support T | j + j(T) |
| Two, negative pair, old supports T,W | j + j(T) + j(W) + j(T union W) |
| Two, positive pair, disjoint old supports T,W | j + j(T) + j(W) |

For a positive late pair an early label cannot attach to both; for a negative pair it can, if its old support avoids both late supports. Sum d^r over ordered late choices and the signed unions U. This also works for r=0. Apply any prefix by the corresponding exact transition weights. This yields integer values for every test in the certificate. The [checker](ramsey_word_span_certificate.py) verifies 63 small tail evaluations by direct labeled extensions and computes the modular rank from the specified power sums. No 37-step catalogue is an input.

## Interpretation

A square invertible test matrix means that its word sums can be linearly combined to give a delta function on *any* one of the 176 parent shapes on this slice. Any invariant positive-pattern observable restricted to this slice is therefore generated as well. Equivalently, two rational population vectors with identical counts for every future unmarked graded word must coincide shape by shape. This rules out a lower-dimensional linear state for **arbitrary populations on this slice** that answers all words. It does not rule out a factored symbolic formula, a reduction at fixed horizon, or a formula for the particular population reached from the empty graph.
