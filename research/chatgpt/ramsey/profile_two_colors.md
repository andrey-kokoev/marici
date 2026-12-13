# A contradiction between the two colors for partial matchings

**Question:** Can the common neighbors needed to hide an internal contact
coexist with the prohibition for the other color?

**Answer:** No in the following range. Select a color c with prohibited
order b >= 11. Let the other color e have prohibited order a <= b.
Between each two parts require that each site have at most one c contact
to the other part. Use at least two parts. If every part other than the
part of the marked pair has at least b-2 sites, the pair cannot stay hidden.
The part of the pair can have any size. In particular this excludes the
construction for all equal orders b >= 11. No condition on the colors
inside the parts is necessary other than legality.

This result is about internal pairs. It does not concern a pair between
parts or a partition with just one part. The number 11 is sufficient for
the proof. It is not a claim that smaller orders permit concealment.

## The two incompatible counts

Put k = b-2. A large part has at least k sites. The proof uses two facts:

1. If p inside A stays hidden and all parts other than A are large, the
   [overlap bound](profile_overlap.md) requires at least 2k large parts
   **outside** A. It uses the obstruction to a sequence of c toggles at p.
2. If k >= 9, any 2k large parts alone contain a c clique of order k+2
   or an e clique of order k+2. This fact does not use p or concealment.
   We prove it below.

Either clique violates the rule when a <= b. Thus a legal pair of parents
cannot meet both requirements. In fact, the observer can expose p by old
toggles alone: legality forces fewer than 2k large parts outside A, and
then the overlap test supplies the toggles. The clique proof is not an
instruction to add or delete sites in the experiment.

## How to select a clique of the other color

Assume there is no c clique of order b. In each of 2k large parts, consider
only k sites for the proof. All cross-part contacts on these sites still
satisfy the matching condition. Reserve two parts B and C. We will select
an e clique T of k sites in distinct unreserved parts. We want at least
two choices left in B and at least one in C that have e to all of T.
Then choose the site in C first. It excludes at most one choice in B.
This gives k+2 sites, all joined in e.

For a reserved part X and a partial selection T of size t, let F_X be the
sites of X with c to at least one selected site. Define

    s_X = t - |F_X|.

Each additional site excludes at most one new site in X. Thus s_X cannot
decrease. When t = k, exactly s_X choices remain in X. A site without a
c match in X increases s_X by one. Two sites with the same c match in X
also increase it by at least one, provided we can select both.

### A counting test for increasing s_X

Take all sites in unused, unreserved parts that have e to every site of T.
Call them candidates. There are at least

    (2k-2-t)(k-t)

candidates. In each unused part the t selected sites exclude at most t
sites in total. We claim that if the number of candidates exceeds

    k (k - |F_X|),

we can increase s_X by at least one with at most two selections.

If one candidate has no c match in X or its match is already in F_X,
select that candidate. Otherwise group the candidates by their c match
in X outside F_X. There are at most k - |F_X| groups. Some group has at
least k+1 candidates. They are in distinct parts because a site of X has
at most one c match in each part. If every pair in this group had color c,
the group with its match in X would contain a c clique of order k+2.
Thus two candidates in the group have color e to each other. Select them
both. They exclude only one new site in X. This proves the counting test.

### Three increases suffice

Start with T empty. First obtain s_C >= 1. Then obtain s_B >= 2. Skip an
increase if the target count is already sufficient. At most three uses of
the counting test are necessary. Before each use t <= 4.

Whenever an increase is still necessary, s_X <= 1. Thus |F_X| >= t-1.
The difference between the candidate lower bound and the required count
is at least

    (2k-2-t)(k-t) - k(k-t+1)
      = (k-2-t)(k-t) - k
      >= (k-6)(k-4) - k
      = (k-8)(k-3) > 0  for k >= 9.

Thus every required increase succeeds.

At most six sites have now been selected. Complete T to k sites by taking
one compatible site at a time from an unused, unreserved part. There are
2k-2 unreserved parts. For t < k at least k-t sites remain available in
each unused part. The two counts cannot decrease. Finish with C and B as
specified above. All selected sites in the resulting e clique are in
distinct parts. This proves fact 2.

## More than two reserved parts

The same argument applies when a = k+d for a positive integer d. Reserve
d parts among M large parts. Require counts of at least 1,2,...,d in these
parts. Apply the test until each count is sufficient, in that order. Then
finish T to k sites and choose one site from each reserved part in order.
The i-th part has at least i choices before the first i-1 parts exclude at
most i-1 of them. The result is an e clique of order k+d.

Here are sufficient conditions for the argument. Put h = d(d+1)-2. Require

    k >= h+2,    M >= k+d,    (M-d-h-k)(k-h) > k(d-1).

At most d(d+1)/2 increases are necessary. Thus t <= h before each test,
and the count being increased is at most d-1. The difference in the test
is at least (M-d-t-k)(k-t) - k(d-1), positive by the stated conditions.
The first factor is positive at t = h, so using h gives a lower bound.
The first two conditions give room to finish T. In particular take M = 2k
from the overlap bound. For every fixed d these conditions hold for all
sufficiently large k. Hence even a fixed excess of the other prohibited
order over b does not permit this construction for arbitrarily large b.

For k = 8 and d = 2, M = 17 suffices. If A is also large and all outside
parts are large, concealment would supply these 17 parts including A.
Thus [10,10] is excluded in this case too.

## Scope, observation and recovery

For example, under [13,13], concealment would require at least 22 parts
outside A with at least 11 sites each if all outside parts are large. But
those 22 parts already violate the rule. This conclusion also applies to
[13,10] if the matching color has prohibited order 13.

The clique argument applies to either original parent. To use the overlap
test, keep the rule, order, labels and marks fixed. Compare two legal
assignments that differ only at p. In an independent family fix all other
hidden contacts alike. The observer requests undirected toggles and sees
only success or refusal. No original site is removed. If a common accepted
construction reaches such a partition, append the test there. Thus the
obstruction applies at each reachable state, not just at the start.

For an accepted toggle, F and R toggle the same pair. R(F(x)) = x and
F(R(y)) = y because only that bit changes, twice. A refusal is the identity.
Undo the successful steps in reverse order. The clique selection makes no
changes to restore. For a preceding ordered addition the source includes
the chosen legal row, label and marks. Reading the last row and removing
the added site recovers the source. Appending the recovered data to the
prefix recovers the child. Undo later changes first. These are mathematical
proofs in prose, not Agda theorems.

**Unanswered:** Can both the number of independently hidden contacts and
the extension height grow without bound for general mixed contacts? This
proof does not settle that question, even for equal prohibited orders.
