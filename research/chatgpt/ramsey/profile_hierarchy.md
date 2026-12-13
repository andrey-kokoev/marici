# Which tests determine all future additions?

**Question:** If all labeled pair tests agree, must they still agree after
the same legal addition?

**Answer:** No. Under [5,3] one addition can change pair compatibility in
only one of two parents that agree on every one-site and two-site plan.
More generally, under [h+1,3] each step from 2 through h-1 can be the first
step at which two parents differ. After h-1, no new test of the old contacts
is necessary.

## What we compare

Fix the rule, ordered old labels and marks. Compare legal parents on the
same sites. A plan specifies the ordered new sites, their rows on the old
sites and every mutual color. Compare acceptance of each plan, not just
existence or counts. Rows on the old sites can repeat. Do not delete old
sites. A restriction to some new sites retains all old sites and their
order. Use the [contact language](contact_language.md#3-exact-extension-test).

For [h+1,3] take h at least two. In the active case, with all initial cores
and no extra filters, agreement on one-site plans is equivalent to agreement
on the complete labeled [grade-one observation](profile_growth.md). This is
not a statement about a cut or a table after merging labels.

## A sufficient and necessary family of tests

For any fixed rule [r_Y,r_N], and for each color c, retain the answers to
plans with j new sites, all mutual contacts c, for 1 <= j <= r_c-2.
The old rows are arbitrary. At j=1 the two colors give the same test.

**Two parents agree on these tests if and only if they agree on every
finite plan.** Necessity follows by selecting these plans. For sufficiency,
suppose a plan fails in one parent. Select a prohibited c-clique. It has at
least one new site because the parent is legal. If it has at most one old
site, every contact in the clique is specified by the plan, so it fails in
both parents. Otherwise restrict the plan to the new sites of this clique.
Their mutual contacts are c and their number is at most r_c-2. The retained
test fails in both parents. Failure persists in the full plan. Exchange the
parents for the other direction.

Thus one can test a mixed plan by checking the indicated subplans and the
cliques with at most one old site. No test of old contacts at larger orders
of addition is needed. This does not say that every individual test is
necessary or that the full graph can be recovered.

## What changes at the next step

Under [h+1,3] only Y tests remain after the one-site test. For a plan of
j >= 2 new sites with all mutual contacts Y, first check every restriction
that omits one new site. If any fails, stop. Otherwise any prohibited clique
must use all j new sites. It cannot be N. If X_i is the N set of row i on
the old sites, the only remaining cause of failure is a Y clique of order
h+1-j in

    V minus (X_1 union ... union X_j).

At j=h this is a test for a nonempty set, independent of the old colors.
At j=h+1 the new sites alone fail. At j=2 this is the shared-clique test
of [Continuation.agda](Continuation.agda); at j=3 compare the update in
[PartnerGrowth.agda](PartnerGrowth.agda).

For any common legal first row x, testing a plan on the child is exactly
testing that plan with x prepended on the parent. Keep the contacts to the
first new site. Thus agreement through j additions gives agreement through
j-1 after x. Conversely, agreement on first rows and agreement through j-1
on every corresponding child give agreement through j. This is a statement
about tests, not an inverse for projection to their answers.

## Each step can expose one hidden pair

Fix h >= 3 and choose any k with 2 <= k <= h-1. Use disjoint ordered groups
A and B of sizes h-1 and h-k, and two further sites c,d. Fix e in B. Take
the same order and marks in both parents. Specify the N pairs:

- G: all pairs between A and B, and cd.
- H: the same pairs and de.

Every other pair is Y. Neither N graph has a triangle. A Y clique cannot
meet both A and B or contain both c and d. Since |B|+1 <= h-1, the only Y
cliques of order h are A with c and A with d. Both parents are active and
legal. Every legal incoming N set meets A: otherwise it must contain both c
and d. It therefore avoids B. In both parents the legal N sets are exactly
a nonempty subset of A with at most one of c,d.

**All shorter plans agree.** Reject any plan with an illegal individual
row in both parents. Otherwise an N triangle involving de and a new site
is impossible because every new site gives e color Y. A Y clique involving
de in G can use only B and d among the old sites: e excludes A and d
excludes c. This gives at most h-k+1 old sites. With fewer than k additions
it cannot reach h+1. Any other obstruction is common to both parents.

**A common prefix separates the next legal rows.** Add k-1 sites with N
set A on the old sites and Y on all mutual pairs. There is no N triangle.
The common old Y sites are B with c,d, where cd is N. A Y clique using new
sites has size at most (h-k+1)+(k-1)=h. The prefix is legal in both.

Any next site must meet A in its old N set. Hence its contact to each
prefix site must be Y, or there is an N triangle through A. It must give
all of B color Y. In G it must now give both c and d color N: either Y
choice completes a Y clique of order h+1 with B and the k new sites.
But cd is N. Thus G stops.

In H choose old N set A with c, and Y to every prefix site. There is no N
triangle. Any new Y violation would have to use all k new sites by the
old-site bound above (a clique using any prefix site excludes A; a clique
using only the last new site passes its row test). The common old Y sites
are B with d, and de is N. They cannot supply h-k+1 Y sites. Thus H
continues. The complete labeled child observations differ.

For h=4, k=3 take A={a,b,f} and B={e}. All pair tests agree initially.
After the first row A, the two further rows A and A with c, with all new
mutual contacts Y, pass together only in H. Each passes separately in both.
For k=h-1 the example attains the last possible step. No fixed number of
steps suffices over all h. For h=2 the one-site test already suffices.

## Recovery and status

At each legal step the source is the full ordered marked parent with its
chosen legal row. The target is the full ordered child with the last site
specified and the old marks unchanged. F appends the row. R reads the last
row and restricts to the old prefix. R(F(s)) = s: the prefix retains all
old contacts, order and marks, and the last row is the chosen one.
F(R(t)) = t: these data specify every pair, site and mark of the child.
Iteration uses reverse order for removal. See [Contact.agda](Contact.agda).
We compare two parents; we do not propose recoloring as a reversible move.
No inverse is proposed for discarding the graph. The shorter tests fail to
recover the parent in the examples; the other round trip for a choice of
realization is unverified.

These are mathematical deductions, not new Agda theorems. The family uses
no search. It does not impose the intersection conditions of the reduced
[incidence problem](profile_reconstruction.md).

**Unanswered:** Which of these future tests can be recovered after a cut
and a merge of equal observation classes, without the original site labels?
