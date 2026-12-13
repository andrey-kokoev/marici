# When can we choose a mutual contact before we know the row?

Fix a legal ordered parent G, a passing first row x and a domain P of
second rows on the old sites. Let A(y) be the set of colors c for which
`Continuation.PartnerTest.Partner c y` holds. Thus y must pass on G and
its common c contacts with x must have no c clique of order r_c minus two.
The second row with mutual contact c then passes on G+x, and conversely.

## A common test for both colors

Order rows by inclusion of their agreements with x. If w agrees with x
everywhere y does, each shared obstruction at y is also present at w.
This holds for both colors at once. On passing rows this reverses the
inclusion of response sets: A(w) is contained in A(y).

Suppose P contains a greatest row w in this order. Then

    (for each y in P there is a c in A(y))
      iff (there is a c in every A(y), y in P).

Take the response supplied for w. Each other row passes by the premise.
If that response failed there, the same clique would exclude it at w.
The converse uses the common response at each row. These implications
are not inverse maps on response policies: a common choice need not
reproduce the policy's other choices.

For a coordinate mask I at z, the greatest row is explicit:

    w(i) = x(i) on I, and z(i) elsewhere.

No assumption of independence is needed for the exchange: the adaptive
premise already implies it. If the old face is known to pass throughout,
we have the stronger identity

    intersection over y in P of A(y) = A(w).

Thus one row replaces the separate Y and N corners in the face test. A
fixed contact survives exactly if it works at w. The new coordinate is
independent of the old directions exactly if both contacts work at w.
With neither contact available at w even an adaptive policy fails. The
old face check cannot be dropped from this single-row reduction.

[UniformPartner.agda](UniformPartner.agda) proves `transfer`, `Domain.uniform`,
`Domain.relax`, `Cube.exchange` and `Cube.liftColor` directly on the contact
predicates. No choice of a color is implied when both work.

## Exact obstruction outside a coordinate face

For any nonempty passing domain with responses at every row, exchange
fails exactly if some row excludes Y and some row excludes N. The two
witnesses cannot be the same row. A greatest row rules this out but is
not necessary for exchange. The following example is a deduction in prose.

Use [4,4] on four old sites. Color 12, 13, 24 by Y and 34, 14, 23 by N.
Each color is a path, so every incoming row passes. Choose x = YYNN.
Restrict the second row to YYYY or NNNN. The first excludes Y through
12; the second excludes N through 34. Each admits the other contact.
There is no uniform contact. The smallest coordinate face containing both
rows also contains YYNN, which excludes both contacts. Passing to this
larger domain destroys the adaptive premise, not just its uniform version.

## What information can an observation discard?

A deterministic response based only on an observation of y must work
throughout each class of rows with the same observation. Such a response
exists exactly when every nonempty class has a common color (choose Y
when available, else N). For an observation that reads selected sites,
each class of the full cube is a coordinate face. On a restricted domain
it may not be. Under the adaptive premise, it suffices to separate every
pair of rows forced to opposite colors, and this is necessary. For site
observations this says the observed sites must meet the difference set
of every such pair. This is a transversal criterion, not a request to
minimize an observation set.
