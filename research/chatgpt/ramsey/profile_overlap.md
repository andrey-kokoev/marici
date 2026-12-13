# How many parts must supply common neighbors?

**Question:** Can different matchings between parts supply enough common
neighbors to keep an internal contact hidden?

**Answer:** For prohibited order b >= 4, put k = b-2. If every part has
at least k sites, at least 2b-3 parts are necessary. This strengthens the
[matching test](profile_matching.md). Matchings can be partial. With unequal
sizes there is a tradeoff: each small part outside the marked part counts
at most twice, and each large part counts once. The test below also gives a
restriction on which parts can supply the common neighbors.

## Hypotheses and bound

Fix the rule, site order, labels and marks. Choose a color c of prohibited
order b. Partition the sites into nonempty parts. Between any two parts,
each site has **at most one** contact of color c to the other part. There
is no such limit inside a part. Compare legal states G and H that differ
only at p = uv in part A. The color of p is c in H, not in G.

Count the parts other than A:

- L parts have at least k sites. Call them large.
- S parts have fewer than k sites. Call them small.

If L >= 1 and p stays hidden, then

    L + 2S >= 2k.

There is no size requirement on A. If the inequality fails, toggles alone
expose p. The observer need not add a site. In particular, when S = 0 the
total number of parts is at least 1 + 2k = 2b-3. For [5,5], five or six
parts of at least three sites each therefore cannot hide an internal pair
under this contact condition. The previous count required only five parts.

## 1. What each large part must supply

For x in {u,v}, say that x blocks B if some site y in B has the following
properties:

- xy is not c.
- A c clique D of order k outside A and B has c contacts to both x and y.

Use the original contacts for this definition. Call the set of parts met
by D its support. Each such part contains exactly one site of D: x has at
most one c contact to that part. Thus the support has size k.

If p stays hidden, **each large B must be blocked by u or v**. Here is a
proof for partial matchings. Suppose neither endpoint blocks B.

Prepare a c clique Q of order k inside B. Try to give color c to every
pair of a chosen k-set there. If a toggle fails, take the k common c
neighbors that form the obstruction instead. A new violation cannot use
an outside site because that site would need two c contacts to B. Thus
both states give the same answers and the obstruction lies in B. The
observer can calculate Q from the hypotheses and accepted toggles. No
report of the reason for refusal is necessary.

At most two sites in B have c to u or v. If one is outside Q and has c
to all of Q, insert it and remove a site with neither contact. Such a site
exists since k >= 2 and at least one of the designated sites is absent.
Repeat until no insertion is possible. Each insertion increases the number
of designated sites in Q. These are selections, not changes to contacts.

Now give color c to all missing contacts between {u,v} and Q. A new
prohibited clique in G must contain a changed pair xy with x an endpoint
and y in Q. The clique cannot use both endpoints. If it uses a site of B
outside Q, it cannot contain any site outside B other than x: that site
would need two c contacts to B. Only one site of B outside Q can see x
in c. To reach order b, this site must see all of Q in c, contrary to the
selection of Q.

Otherwise the clique needs a site outside B other than x, since 1+k < b.
That site sees at most one member of Q in c. Hence the clique needs k sites
outside B in addition to x. None can lie in A: if one did, a site outside
A and B could not see both it and x in c, and y originally had at most one
c contact to A. Since k >= 2 this is impossible. Thus the k sites form an
original clique outside A and B joined to x and y in c. This would block B.

So G accepts all changes. H must refuse one because Q with u and v would
form a prohibited clique. This proves the claim. Preparation inside B did
not change any contact in the definition of a block.

## 2. Why the same endpoint cannot reuse some parts

Fix x and one witness D that x blocks B. Let C be a part in the support
of D. If x also blocks C, **every witness E for this second block has
support disjoint from the support of D**.

Indeed, let z be the site of D in C. It has c to x. The blocked site y'
in C does not have c to x, so y' differs from z. If the supports overlap,
their common part supplies the same site w in both cliques, since x has at
most one c contact to that part. This part cannot be C because E avoids C.
Now w has c to z by D and to y' by the second block. This contradicts the
limit of one c contact from w to C.

This restriction holds for all numbers and sizes of parts.

## 3. Count the supports

If L+S >= 2k the bound already holds. Otherwise two supports of size k
cannot be disjoint. By section 2, for each endpoint x that blocks any large
part, the support of one witness gives k parts that x cannot block. At
least k-S of them are large. Thus x blocks at most L+S-k large parts.
The same upper bound applies to an endpoint that blocks none: L+S >= k
because section 1 supplies at least one witness when L >= 1 and p is hidden.

Both endpoints together must cover all L large parts. Hence

    L <= 2(L+S-k),   so   L+2S >= 2k.

Equivalently, at a fixed total m = 1+L+S below 2b-3, at least 2b-3-m of
the other parts must be small. This necessary count does not guarantee that
the required cliques or a hidden contact exist.

## 4. Tests after construction

The proof uses a single state pair. It therefore applies at every common
reachable state that has the stated partition property. Otherwise prefix
the separating toggles with the common experiment. In an independent family,
fix all hidden contacts except the tested one to apply this argument.

For example, fix a partition with L >= 1 and add sites to existing parts.
Keep the matching condition and do not create new parts. Each small part
outside A that reaches k sites reduces L+2S by one. If p stays hidden, at
most L+2S-2k of the initial small parts can reach that size. This restricts
the number of parts that can grow past the threshold, not the number of
sites that can be added to a large part. It gives no bound for unrestricted
incoming rows.

## Recovery and scope

A toggle requests a pair, not a direction. The common hypotheses specify
which proposed steps change a contact to c. For an accepted step F and its
inverse R, toggle that pair again. R(F(x)) = x and F(R(y)) = y because the
same bit changes twice. Refusal is the identity. Undo accepted steps in
reverse order. No original site is deleted. Labels, marks, order, rule and
all other contacts are unchanged by either round trip. For an actual
addition the source includes its chosen legal row, label and marks. Reading
the last row and removing the added site recovers that source. Appending
the recovered row and data to the prefix recovers the ordered child. Undo
later changes first. These are prose proofs, not Agda theorems.

**Unanswered:** Can the required common cliques coexist with independent
concealment and unbounded extension height as the rule varies? The argument
does not handle b = 3, L = 0, or arbitrary contacts between parts.
