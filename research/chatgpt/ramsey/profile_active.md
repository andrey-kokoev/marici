# Exact live incidence with compulsory N contacts

**Question:** Can a legal cut realize every reduced live table if the full Y
neighbourhood is forbidden and all N cores must be nonempty?

**Answer:** Yes. Use grade one and N order four. The Y restriction forces a
choice of one site. Each choice gives the same minimal demands. Thus the
choice changes the prefix masses, but not the reduced incidence table.

## Construction and legality

Start with a p by q Boolean table M, with p,q positive. Put b=p+q. On b base
sites use the [incidence graph](profile_incidence.md): a left site i and a
right site j have contact N exactly when M[i,j]=1. All other base contacts
are Y. Add a set A of b+1 auxiliary sites. Give each auxiliary site contact N
with every base site and contact Y with every other auxiliary site. Use the
ordinary rule [b+2,4], Y first, and target N. There are 2b+1 sites.

An N clique has at most one site from each of the three parts (left, right,
A). A Y clique lies entirely in the base or entirely in A. Thus the graph
is legal and A is the unique Y clique of size b+1. A new site with all
contacts Y would complete a forbidden clique. Its N neighbourhood S must
meet A. Also S must contain no N triangle. Every N triangle consists of one
site in A and one base incidence edge. Consequently the exact extension test is

    S meets A, and S contains no base incidence edge.

Both conditions matter for every table with at least one entry equal to one.
The minimal legal N cores are precisely the b+1 singletons in A.

## Check the ordinary transfer

Add the last auxiliary site z by [transfer](check_partner_sets.py). The parent
has b auxiliary sites and b base sites. Its largest Y clique has size b.
Hence its grade-one Y bound allows the full parent. Its grade-two Y bound
excludes each size-b Y clique from the common Y neighbours of two Y-linked
new sites. In particular it excludes A minus z. Thus the transferred grade-one
Y bound excludes A. Each complement of a singleton in A is attainable by an
actual extension, so these are exactly the maximal Y sets.

The parent grade-one N bound excludes every old triangle. The parent grade-two
N bound excludes each old N edge as a common N pair of two N-linked new sites.
Since z has contact N with every base site, transfer excludes z together with
any incidence edge. This accounts for all triangles. Conversely, a set with
no triangle either meets A and passes the extension test, or lies in the base.
In the latter case it is already allowed by the parent grade-one N bound:
the base is bipartite and a single new site cannot violate the parent Y limit.
The transfer retains this old set. Thus the transferred N prohibitions are
exactly the triangles, even though the N bound alone does not require a hit
on A. Intersecting with the core condition supplies that requirement.

## Minimal demands and the cut

Fix one occurrence of the core {a}. For each incidence edge e the triangle
{a} union e gives demand e after subtraction of the core. A triangle with a
different auxiliary site gives a strict superset of e. Remove that superset.
There are no other triangles. No rule fires at count zero. Hence the complete
minimal words are

    (demand {left i, right j}, one occurrence of {a})
    for M[i,j]=1 and a in A.

Read all counts, all auxiliary demand bits and the left demand bits. Leave
only the right bits unread. Each live prefix specifies a and i. Each live
suffix specifies j. The decision is M[i,j], independent of a. No empty suffix
or additional probe is live. Equal rows and columns merge and zero rows and
columns disappear, just as in the empty-core case. This also covers the zero
table, which has no live words.

Each original live row occurs b+1 times as often as before. Column weights
are unchanged. The accepted mass is (b+1) times the number of ones in M.
This proves exact **reduced incidence**, not arbitrary prescribed masses.
The minimum observation count is unchanged, so the set cover reduction in
[the empty-core proof](profile_incidence.md) also works with compulsory N
contacts and N order four. The Y order still varies with the input.

## Example and checks

For rows 100, 010, 001, 111 use [9,4] on 15 sites. The eight singleton cores
give 48 accepted words. Reduction gives four rows and three probes. There is
one shared triple and no pair row.

[check_profile_active.py](check_profile_active.py) enumerates parent clique
restrictions and transfers the last site. It checks the core list, triangle
rules, explicit minimal words, and joint classification from the live prefixes.
It compares the reduced signatures and both live weights for all 170 tables
with 1 <= p,q <= 3 and p+q <= 5, plus the triple example. This is a finite
check. The general argument above is mathematical, not an Agda proof.

**Follow-up:** [The Fano obstruction](profile_fano.md) shows that N order
three cannot realize every reduced table at an initial grade-one cut when
the Y restriction forces nonempty cores.
