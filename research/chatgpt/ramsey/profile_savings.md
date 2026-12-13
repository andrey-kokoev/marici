# Independent savings from connected groups of probes

**Question:** Can a connected group save more than one probe at a legal cut?
**Answer:** Yes. The reverse crown cuts below give unbounded savings in one
connected group. The maximum sum of independent savings gives the exact
minimum for any finite reduced cut.

## What to count

Use the [probe problem](profile_probes.md) with r distinct live rows and one
rejecting sentinel. The full column set distinguishes all r+1 rows. Count
probe classes, not the number of concrete suffixes in each class. The baseline
is r probes: while two rows agree, add a column that separates them. Each
step adds at least one block to the initial partition with one block.

For a group P of columns let V(P) be the union of their row supports. Let
s(P) count the distinct **nonzero** answer patterns on P. Define

    gain(P) = s(P) - |P|.

Count patterns, not rows in V(P). One column on 100 rows gives one nonzero
pattern, not 100. Rows with the same pattern still need to be separated.
A group is connected if one can pass between any two of its columns through
columns with successive intersecting supports. Two groups are independent
here if their full supports are disjoint, not just their column names.

## Packing theorem

Let G be the maximum sum of gains over independent connected groups with
positive gain. Permit the empty collection. Then

    minimum number of probes = r - G.

**Construction.** Select all columns in a packing. A row can have nonzero
answers in only one group. The nonzero patterns of different groups are
therefore distinct. Their counts add. The sentinel supplies the zero pattern.
At most r minus the sum of the pattern counts further splits are necessary.
Each split costs one probe. Add the cost of the selected groups. This gives
at most r minus the packed gain, even if a group does not separate all the
rows in its support.

**Converse.** Split any minimum family into connected components. Their
supports are disjoint. Their nonzero pattern counts sum to r because the
family distinguishes all live rows and rejection. Thus their gains sum to
r minus the optimum. Omit components of nonpositive gain to get a packing
worth at least this much. The construction proves the reverse inequality.

The same argument works inside any available connected component. In
particular, a connected part permits a saving of at least two iff some
selection inside it has at least two more nonzero patterns than columns.
With support size at most two, a connected group of k columns covers at most
k+1 rows. Positive gain then requires a three-vertex path and is at most one.
Two edges of such a path already give one. This recovers the earlier formula.
For general supports, generation of the connected groups can itself cost
exponential time. The identity is not a speed guarantee.

## Smallest witnesses and a bound for size three

One or two columns give at most one or three nonzero patterns, respectively.
A saving of two therefore requires at least three columns and five patterns.
The following legal example attains both bounds. Read the columns as probes.

    pattern    left   centre   right
       100       1       0       0
       010       0       1       0
       001       0       0       1
       110       1       1       0
       011       0       1       1

The support sizes are 2, 3, 2. Each probe has a private row, so all are
mandatory. The zero pattern is reserved for rejection.

More generally if each column has size at most d, at most k of the s nonzero
patterns on k columns can have weight one. Count ones on one representative
per pattern. Then 2s-k <= dk, so a complete family needs at least
ceil(2r/(d+1)) columns. For d=3 equality r=2k requires all k private patterns
and k patterns of weight two. Every column then occurs in two pairs. The pairs
form a simple graph of degree two on the columns, hence a union of cycles.
Conversely these patterns suffice. A triangle gives six records on three
probes. This last construction is an abstract incidence example, not a proof
that the cycle occurs in a legal contact cut.

## A legal family with unbounded connected savings

Use the [legal crown at grade n](profile_width.md), n >= 3, with rule [3,2n].
Read all counts and the B bits with indices greater than t, where 1 <= t < n.
Leave all A bits and the first t B bits unread. Set T={1,...,t} and m=2^t-1.
A probe is a suffix demand. Name the probes as follows:

* L_S for the A demand indexed by S, including the empty set; X=L_[n].
* R_S for each nonempty B demand indexed by S contained in T.

There are exactly the following nonzero row signatures, viewed as sets of
probes with answer one:

    {p} for every probe p,
    {L_S,R_S} and {X,R_S} for each nonempty S contained in T.

**Exhaustion.** For fixed counts there are at most two minimal demands. They
are on opposite sides. Both can give the same prefix only if the B demand
uses no examined bit. It must then be a proper subset of B. By the crown
rules its indices are the support S of the matched cores. The A demand is
then either the same index subset or all of A. If the examined bits differ,
each prefix accepts just one suffix. The empty demand occurs alone.

**Existence.** Use only matched cores on S to obtain the first pair. Include
a whole B core to obtain the second. For a private L_S with S nonempty and
proper, use the matched cores on S and a whole A core. The B demand is full,
so the examined bits separate the two prefixes. Both whole cores give the
private X. All copies of one whole core give the empty demand. To obtain a
private R_S, use matched support S plus one examined index. The B prefix now
differs from the A prefix. All these choices fit n occurrences. Repeat any
chosen core to reach n.

The private signatures force every probe. The pair signatures connect X to
each R_S and each R_S to its L_S. This single connected part contains 2m+1
probes and 4m+1 rows. All other probes are isolated. Thus for the entire cut

    live rows r     = 2^n + 3m
    minimum probes  = 2^n + m
    connected gain  = 2m = 2^(t+1) - 2.

For n=3, t=1 the connected part is the five-pattern table above. The complete
cut has 11 live rows and 9 mandatory probes. For t=n-1 the saving is 2^n-2.
This gain grows with the support size of X. It is not a fixed-size-three
construction for large t. Saving probes relative to r does not imply that any
available probe can be removed.

## Checks and scope

[check_profile_savings.py](check_profile_savings.py) compares direct connected
packing with independent subset optimization on all 31,794 separable systems
on zero through four live rows with distinct nonempty columns. It also checks
a linked example with two independent gains and the six-row cycle example.
It enumerates grade-n core multisets for n=3 through 8 and checks the predicted
signature sets at all 27 cuts. At n=3 it also compares row weights and column
sizes with the joint sweep and checks the forced set, optimum and packing.
These are finite checks. The general proofs above are mathematical, not Agda
proofs.

**Follow-up:** [Legal cycles and prescribed graphs](profile_cycles.md) realizes
every cycle length at support size three, and every simple graph of shared
pairs with private rows.
