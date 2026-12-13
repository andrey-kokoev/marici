# Compare cut records before building the suffix diagram

**Question:** Do two [width records](profile_width.md) at the same cut admit
exactly the same remaining assignments? **Answer:** Compare the two decisions
on reachable vectors of capped counts. A difference gives a concrete suffix.
The calculation needs neither the explicit minimal pairs nor the suffix diagram.
It can still take exponential time.

## Fix the domain

Use the same rules, horizon h and set of read coordinates for both records.
A word is accepted if it is a **minimal** failed test. A suffix over budget
is rejected. The prefixes can have different remaining budgets. Each rule
(A,F,j) requires all labels of A and at least j occurrences whose cores supply
F minus the demand. Each record retains the ordinary rule result so far and
the rule results after one deletion from the prefix.

## Separate demand choices and grades

1. Group unread demand labels that have identical membership in every A and
   every missing set F minus K. A group need only be all present or all absent.
   If it is mixed, deleting one present member leaves all conjunctions unchanged:
   each affected conjunction already lacks another member. Neither record can
   accept that word. This is a sufficient grouping, not the coarsest grouping.
2. Feed the remaining demand bits first. This is only a choice of evaluation
   order: all tests refer to the same coordinates. Update the deletion records
   too. Let p be the number of core occurrences already read, q the suffix
   count total, and t=p+q. Reject if t>h.
3. A hit at j<t prevents minimality. Keep its j witnesses and delete an unused
   occurrence. A hit at j>t is impossible. At j=t a count deletion cannot leave
   a hit of that grade. Thus acceptance requires an ordinary hit at j=t, no
   lower-grade hit, and no grade-t hit after a demand deletion. Lower grades
   need no extra deletion test by monotonicity. The stored prefix deletions
   can include count deletions harmlessly. These arguments include j=t=0.

Only try q=j-p >= 0 from **either** record, within that record's budget. If
there are no unread counts require q=0. For each such q and demand choice,
the two predicates each have the form

    (some positive threshold test holds) AND (no blocking test holds).

Here 'positive' means a test for acceptance, not that its threshold is nonzero.
Each test is a pair (E,k): the sum of unread counts in E must be at least k.
E is the mask of eligible unread counts. Subtract the completed contribution
from j to get k. A failed mandatory condition removes the test. Drop k>q and
impossible empty masks. A nonpositive k gives a constant hit. In a disjunction,
(E,k) implies (G,l) if E is contained in G and k>=l. Remove the stronger test.
The same implication from a positive test to a blocker removes that positive
test. Equal reduced formulas certify equality on this slice. Unequal formulas
alone do **not** certify a difference.

## Compare on common reachable scores

Collect all remaining threshold tests from both records, including blockers.
Group unread counts with identical membership in every mask E. A class of
counts contributes only its total v. With repetitions allowed, all v copies
can go to a single representative. This would not hold with independent
upper bounds on individual core multiplicities.

Start with (used=0, scores=0). For each class g and each v from 0 to q-used,
update each score by

    z'_i = min(k_i, z_i + v [g belongs to E_i]).

Retain one witness per (used+v, z'). Require used=q at the end. This works
because cap(k,cap(k,x)+v)=cap(k,x+v). Induction over classes gives exactly
the reachable scores: each allocation extends an earlier one, and each step
can be realized by the stored representative. With no classes only q=0 is
possible. Each layer needs at most (q+1) times the product of (k_i+1) entries.

The records are equivalent iff both predicates agree on every reachable
score at every slice. Every accepted word occurs in some slice. Each score
has a concrete witness. Evaluating on unreachable Boolean combinations of
thresholds could incorrectly distinguish two records. The implementation
returns a sparse assignment on disagreement, with omitted counts zero.

## Calculate one boundary at a time

From the live representatives of the preceding layer, form the one-coordinate
extensions. Discard records equivalent to rejection. Retain one representative
of each remaining equivalence class. Equality of suffix languages persists
when fixing the first suffix coordinate, so no discarded record can introduce
a new live child. This also handles unequal budgets: any value that only the
larger budget permits must lead to rejection if the records are equivalent.
The number of representatives is the exact live width for this order.

## Example

Use the [single N edge example](profile_counts.md) at n=20. The rule is
(empty,{a,b},18). Read demand {a,b}, then counts for the core {a,b} and one
singleton. Compare (1,1) with (0,2). The two records differ after a demand
deletion: the first retains one eligible occurrence, the second none. Neither
can reach 18 after that deletion. Both accept exactly total 16 on the 17
remaining singleton counts. The reduced formulas agree without constructing
any of the binomial(32,16) = 601,080,390 accepted suffixes.

## Verification

[ProfileInterface.agda](ProfileInterface.agda) proves the cap identity and
the abstract equivalence and witness transfer for a common score map, given
that both decisions factor through it. The concrete slice and reachability
arguments above are mathematical proofs. [check_profile_interface.py](check_profile_interface.py)
checks the comparator against explicit suffix families on 381 graph-derived
histories in three orders. It checks every reported difference by its witness.
It also checks 120 seeded synthetic systems against direct evaluation. The
six-site crown calculation reproduces every live width of two reference
diagrams, with peaks 29 and 17. The reference diagrams are not inputs to
`live_widths`.

**Follow-up:** [Joint classification](profile_joint.md) computes both record
and continuation classes with one weighted score map per demand and total.
It removes pairwise comparisons but does not guarantee a smaller score space.
