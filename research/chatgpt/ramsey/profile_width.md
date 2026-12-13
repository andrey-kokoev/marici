# What must cross a cut in the coordinate order?

**Question:** Can we use incidence to decompose the [counting rules](profile_counts.md)
and select a coordinate order? **Answer:** Yes. The order can change peak
width from linear to exponential on the same legal graph. A small incidence
cost is useful, but need not give the least possible diagram width.

## Independent calculations and shared inputs

A rule r=(A,F,j) fails a test (D,m) if A is contained in D and the sum of
eligible counts reaches j. Each term has scope

    {count for K} union {demand bits for labels in F minus K}.

It contributes m(K) if all those bits are one, and zero otherwise. For j=0
omit all terms. The rule scope also contains the bits of A. A label that K
already supplies does not connect that term to the demand. Two terms that
share no coordinate can be evaluated separately. To join their totals use
addition capped at j. A shared coordinate must have the same value in both
calculations. All positive-threshold rules use the same count coordinates,
even when their prohibited sets are disjoint. The total count limit h is
also shared. Disjoint prohibited sets alone do not justify a product.

Failure is a union over rules. Compute each rule's minimal failures, extend
by zeros on unused coordinates, unite, then remove dominated pairs. This is
exact: a global minimal failure must be minimal for every rule it triggers;
any strict smaller failure would contain a minimal failure of some rule.
For disjoint rule scopes nonzero local minima cannot dominate each other.
An empty test that fails dominates everything. With overlap use the global
filter. For example, a mandatory-only rule requiring a and another requiring
a,b give just {a}, not {a,b}. A deletion need only make **one** rule fail.
We need not retain which deletion gives the same result in another rule.

## A bound from the incidence at a cut

At a cut P (the coordinates already read), a term is open if its scope meets
both sides. For each rule retain:

* a failure of the mandatory test, or the completed total capped at j;
* for each open term with unread count, one bit: are all read labels present?
* for each open term with known count, its value capped at j, or zero if a
  read label is absent. Zero already includes the blocked case.

The scopes and P determine which entries are needed. An unread term needs
no entry. When a term closes, add its contribution and forget it. Thus if u
open terms have unread counts and v have known counts, at most

    R_r(P) = 1 + (j+1) 2^u (j+1)^v

records suffice. The leading one is the dead mandatory test. For minimality
also store, **per rule**, the set of records after a single prefix deletion.
Each step updates that set and adds the record for deleting one unit of the
new coordinate if positive. Use the original remaining budget, not a larger
budget after deletion. At the end require a hit and no deletion hit. Upward
closure makes a single deletion sufficient. The diagram's live width is at
most

    (h+1) product_r (R_r(P) 2^R_r(P)).

This loose bound includes untouched and completed rules. Untouched rules
need only know whether the prefix has a positive coordinate (a deletion is
possible). Completed rules need only two aggregate flags: any hit, and any
hit after a prefix deletion. A later positive coordinate makes a completed
hit a deletion hit. Thus one may also use a factor 8 and restrict the product
to rules whose scope crosses the cut. Constant rules are completed at entry.
These are upper bounds, not predictions of node count or execution time.

## A legal family with an exponential order effect

Take n >= 3 and rule [3,2n] (Y first). Use two sides A={a_i}, B={b_i} of
size n. The Y edges are precisely a_i b_k for i != k. This is the crown
graph. N has two cliques and the matching between them. There is no Y
triangle and the largest N clique has size n. Use the ordinary graph with
no extra reference restrictions. Stop the calculation at grade n, not the
full possible grade 2n-2.

The maximal Y neighborhoods are the sides and the matched pairs: a mixed
independent set in Y can only contain one matched pair. N imposes no extra
one-row restriction. Thus the N cores are A, B and K_i=V minus {a_i,b_i}.
Below grade n all-N contacts pass. At grade n the only minimal prohibitions
are A and B. To check this also for transferred bounds, add b_n last. A is
excluded by the old grade n bound. B is excluded by the old grade n+1 test
on the N neighbors of b_n, since they include B minus {b_n}. Conversely,
to realize any maximal demand omitting a_i and b_k, link an N block of n
rows entirely in N except for one Y contact to each omitted label, on two
different rows. No row has two Y contacts and neither N clique of size n is
common to the block. Smaller groups cannot violate the limit. These actual
rows certify all required upper bounds.

At this horizon every minimal failure has total count n. Write S for the
indices of positive K_i counts. For any such multiset the two candidate
minimal demands are

    D_A = A if m(B)>0, otherwise {a_i : i in S};
    D_B = B if m(A)>0, otherwise {b_i : i in S}.

Remove proper supersets. The two demands are disjoint, so this matters only
when one is empty (all n copies of one whole side). There are exactly
2 binomial(2n+1,n) - 2 minimal pairs.

**Split order.** Read all A bits first. For each nonempty subset S, a suffix
with zero B bits, zero whole-side counts and total n on exactly the K_i in S
accepts that prefix and no other nonempty A prefix. Thus at least 2^n-1
live suffix languages are necessary at this cut.

**Grouped order.** Read the two whole-side counts, then each triple
(a_i bit, b_i bit, K_i count). Keep the total up to n, flags for positive
whole-side counts, and flags for agreement with the two candidate demand
patterns (including zeros on the other side). Track whether either candidate
is empty to remove supersets. Inside a triple keep at most two extra bits.
The width is O(n), hence O(n^2) nonterminal nodes. This bounds the reduced
diagram, not the number of intermediate records in a general construction.

## Choose an order

For any cost c(P) that depends only on the set of read coordinates, use

    W(empty) = c(empty)
    W(P) = max(c(P), min over x in P of W(P minus {x})).

Choose the last coordinate x that attains the minimum. The recurrence is
exact by splitting orders according to their last coordinate. It examines
exponentially many subsets. The incidence proxy uses the product of R_r
for crossing rules, without the deletion sets. For a small exact oracle,
group accepted tests by prefix and count distinct nonempty suffix families.
This number depends only on P: reordering either side renames coordinates
bijectively. It equals the live width of the reduced diagram at the cut
(with no skipped levels). The oracle needs the explicit pairs, not just the
incidence proxy. The empty language can be handled separately with width 0.

## Checks

[check_profile_width.py](check_profile_width.py) compares three orders with
the explicit basis on 381 three-site histories. It also tests a synthetic
single-rule family and the two-rule crown family. The latter starts from the
derived cores and rules. For n=3 the proxy-selected order has peak width 23,
the grouped order 17 and the exact optimum 14. The proxy is not an optimizer
of actual width. For n=6 the split and grouped orders have widths 324 and 35,
respectively, with 1505 and 480 nonterminal nodes. Both accept 3430 pairs.

[ProfileWidth.agda](ProfileWidth.agda) proves the per-rule split and join of
single-deletion witnesses and the local-to-global filter. It assumes the
prefix and suffix deletion relations. The width bounds, order recurrence and
graph construction above are mathematical arguments, not Agda theorems.

**Follow-up:** [Compare cut records](profile_interface.md) calculates exact live
widths for a fixed order without constructing the full minimal family. It does
not remove the subset search for an optimal order.
