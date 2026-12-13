# Classify records and continuations together

**Question:** Can we use one calculation for all records at a cut? **Answer:**
Yes. Build one common score map per remaining demand and count total. Each
reachable score gives a set of accepting records. Equal sets identify
continuations. Membership in these sets identifies records. No pairwise
record comparison or explicit list of accepted words is required.

## The two equivalences

Fix the rules, horizon h and coordinate cut. On either side permit every bit
assignment and every count assignment of total at most h on that side. Let
M(x,u) mean that prefix x and suffix u together form a minimal failed test.
Reject combined totals above h. In particular this is not the relation of
all failures. Rows are equal if they agree on every suffix. Columns are equal
if they agree on every prefix. A live class has at least one acceptance.

For a suffix u let C(u) be the set of candidate records that accept it. Then

    u and v have equal columns  iff  C(u) = C(v),
    x and y have equal rows     iff  every C contains both or neither.

This is an induced partition in each direction, not a bijection between the
classes. Each product of a row and a column class has a constant decision.
Removing duplicate rows cannot merge two different columns: keep one row
from the class of any distinguishing row. The converse holds too. Therefore
one pass gives both partitions. Alternating reduction to a fixed point is
unnecessary. A permanently rejecting row or column can be implicit.

## Construct the columns without enumerating suffixes

Use the [interface reductions](profile_interface.md) for the whole layer.
Take the union of possible suffix totals q=j-p over **all** records. Use
one common demand grouping. For each demand choice and q, form all residual
thresholds (E,k), including deletion and lower-grade blockers. A record with
insufficient budget rejects. Give each threshold two bit masks: the records
for which it is positive, and those for which it blocks. If z is the joint
vector of capped scores, the column is

    (union of positive masks with z_i = k_i)
      minus (union of blocker masks with z_i = k_i).

All coordinates of z must come from the same allocation. Independently
reachable scores for different records need not be jointly reachable.

Group unread count coordinates by their membership in all the masks E.
For a group of g coordinates contributing v copies, multiply its incoming
weight by binomial(v+g-1,g-1), the number of nonnegative distributions of
v among g named counts. Add the weights at matching (used, capped scores).
Retain one concrete allocation per entry. At used=q add each weight to its
column. Different demand choices and totals are disjoint. Different scores
can give the same column. The weight counts assignments, not permutations
of occurrences. With no unread counts only the empty allocation is possible.

For a side with b demand bits and c counts, its size is 2^b binomial(h+c,c).
Subtract the total live weight from this size to obtain the rejecting class.
This includes omitted demand choices, omitted grades and unreachable live
prefixes. The rejecting class can be empty.

## Retain a small set of distinguishing continuations

Start with one block of all candidate records and a rejecting sentinel.
For each new column C replace each block B by its nonempty parts B intersect C
and B minus C. Keep a witness suffix as a **probe** only if C splits a block.
If C does not split any block it cannot split a later subblock either. After
each step the probes induce the same partition as all columns seen so far.
Keep all distinct column weights separately if the dual classification is
required. A column that supplies no new probe can still be a distinct class.

With r live record classes there are r+1 final blocks including the sentinel.
Each retained probe adds at least one block. Thus at most r probes suffice.
At least ceil(log2(r+1)) binary probes are necessary to distinguish all these
blocks. The procedure does not minimize the number of probes.

## Propagate weights and check the total

Carry one representative of each live block and the number of prefixes it
represents. Extend it once per next value, passing the entire weight. This is
exact even when the original records have different budgets. Equal rows have
equal restrictions to each next value. A value outside one member's budget
must lead to rejection for all members. Dead prefixes cannot become live.

Let a_i and b_j be live row and column weights, and H_ij the reduced relation.
The accepted word count is sum over H_ij=1 of a_i b_j. It is invariant across
cuts. Reversing the order at the complementary cut transposes H up to class
names and exchanges the weights. In particular the live column width is the
live row width for the reverse order at the complementary position.

## Checks and limits

[check_profile_joint.py](check_profile_joint.py) checks both partitions,
weights, reduced incidences and probe signatures against explicit words at
6,699 cuts over 381 small graph-derived histories in three orders. It also
tests the empty coordinate set, and the six-site crown in two orders and
their reverses. After all six demand bits in the split order, the crown has
15 live rows, 20 live columns and 14 retained probes. After the next count
there are 29 live rows, 26 live columns and 26 probes. All cuts count 68
accepted words.

For the [single-edge family](profile_counts.md) at n=20, all 40 cuts count
9,075,135,300 accepted words. Just after the demand bits the two live demands
are empty and {a,b}. The former accepts only 18 copies of the two-label core.
The latter accepts every other multiset of size 18. The two live column
weights are 1 and 9,075,135,299. This run does not construct the explicit basis.

[ProfileJoint.agda](ProfileJoint.agda) proves constancy on rectangles,
recovery from representatives in both directions and the abstract probe
refinement steps. The weighted recurrence and implementation are not Agda
proofs. The calculation stores distinct masks, not the original relation.
If all classes are singletons the reduction need not save space. The common
score vector can be larger than in any pairwise comparison. There is no
unconditional speed bound in favor of the joint method.

**Follow-up:** [Minimum probes](profile_probes.md) uses unresolved groups
instead of constructing all pair differences. For probes that accept at most
two live rows, it gives an exact formula using disjoint three-vertex paths.
