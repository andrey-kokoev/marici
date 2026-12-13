# How construction changes Boolean differences

The growth laws are mathematical deductions. The last section links to a
separate Agda proof for the change of coefficients under duality. Use the
actual ordered parent G, a passing first row x, and a candidate y on the
old sites. Let p be the site added by x. Write c for the contact of y
with p. Use 0 and 1 for false and true. All sums below are modulo two.

## The structural change that matters

Let L(y) indicate that y passes on G. Put S = {i : y(i) = c}. Let F_j(S)
indicate an old c clique of order j in S. Let X be the c contacts of x.
For prohibited order r_c, set j = r_c − 1. Define

    B_c(y) = F_{j−1}(S ∩ X)
    D_c(y) = B_c(y) (1 + F_j(S)).

B is the shared obstruction in `Continuation.PartnerTest`. D is the
change of the boundary clique layer, not the prohibited layer. For j ≥ 3
it is `Delta.DeltaTest.Change` at excess j − 3, with S encoded as the
selected set. For j = 2 the same formula describes an edge change.

Write H_c(y) for the child pass indicator at fixed c. Continuation gives
H_c = L(1 + B_c). Since L F_j(S) = 0, we have

    H_c + L = L B_c = L D_c = E_c.

Thus E_c detects exactly the newly excluded rows. D_c alone can include
rows that already failed the other color. On a passing row E_c = D_c.

## All orders of difference

Fix any center z. Write f[I] for the sum of f(z flipped on J) over all
J contained in I, including the empty set and I. This is the mixed flip
difference at z. In particular f[∅] = f(z). The inverse formula uses the
same sum: each proper subset occurs an even number of times.

    E_c[I] = sum_{A ∪ B = I} L[A] D_c[B]
    H_c[I] = L[I] + E_c[I].

The pairs are ordered and can overlap. To prove the product rule, expand
both factors at each vertex by the inverse formula. A pair A,B occurs
2^(|I| − |A ∪ B|) times, which is odd exactly when A ∪ B = I. In particular
the product rule is not exterior multiplication. The same rule composes
successive survival factors after they are pulled back to a common cube
by restriction to the coordinates each test uses.

At child center (z,b), the difference that also flips p is

    H[I ∪ {p}] = H_b[I] + H_opp(b)[I] = E_Y[I] + E_N[I].

The inherited term cancels. The new direction detects a difference
between the two losses, not their union. On an old face I, L is constant
one on the entire subcube. For every J contained in I, E_c[J] = D_c[J].
For nonempty J there, H_c[J] = D_c[J]. Thus on an old face the change in
legality needs no product correction.

## What the triangle data predict

For a fixed parent, if both prohibited orders are at least four, equal
labeled triangle changes for two passing first rows give equal D_c for
both colors by `Delta.agda`. Hence they give identical child pass tables,
all mixed differences, and all child face tests with corresponding labels.
This is one step of prediction. It need not identify the chosen row.

The threshold matters. For rule [3,3] take one old site. First rows Y and
N give no triangle changes. A second row Y with mutual contact Y fails
after Y and passes after N. The missing boundary change is an edge.

## Why the new direction alone is insufficient

For rule [4,4], put a Y edge on one pair of old sites and an N edge on a
disjoint pair. Color the cross edges Y. Let x = y be Y on the first pair
and N on the second. Both rows pass on the parent: neither color class of
the row has three sites. Each mutual color completes a prohibited clique.
Thus E_Y(y) = E_N(y) = 1, but the difference in direction p is zero.
A different passing y can have both losses zero (exchange the two colors
of y). The same zero difference then means both contacts pass. One fixed
slice together with the new-direction differences recovers both slices.

## Duality sums interactions over supersets

Use complete Boolean tables, not just upward families. Write C for input
complement, D f = 1 + C f, M for the subset sum, and U for the superset
sum. Let e and t indicate exactly the empty set and full set respectively.
Composition acts from right to left. `DifferenceDuality.agda` proves
M² = id, M C = U M and M D M a = e + U a for arbitrary tables. This is a
standalone table proof, not a conversion from the predicate representation
in `ContactDuality.agda`. Check with `agda --safe -Werror DifferenceDuality.agda`.

For nonempty I the dual coefficient is the parity of all original
coefficients indexed by supersets of I. At the opposite background this
is just the original mixed difference: flipping coordinates commutes with
complement, and the constant 1 cancels. For a change E = H + L the two
constant terms cancel even at the empty index. Thus M(D H + D L) = U M E.
For the fixed-color growth law above, E = L Δ. This is a Boolean table
identity. Apply the contact interpretation of duality only to upward data.

Further deductions: C M C = U, so D M D f = U f + 1 + t. Put A = M C.
Then A³ = (M C M)(C M C) = U² = id. Since M D f = A f + e and A sends
e to t, t to 1 and 1 to e, (M D)³ f = f + e + t + 1. It toggles exactly
the nonempty proper subsets for nonempty ground sets. Six applications
restore every table. This is a law of the representation, not a sequence
of graph additions. Intermediate tables need not be upward.

A single obstruction requiring all sites has only the full coefficient.
Its dual requires any one site and has every nonempty coefficient. Thus
minimal supports need not survive duality. Maximal nonempty supports do:
a maximal coefficient has no strict superset to cancel it, and no new
support can occur outside the downward closure of the original supports.
