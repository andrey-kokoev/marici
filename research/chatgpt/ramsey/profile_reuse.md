# How many refusals can use the same clique?

**Question:** Can the same obstruction serve many independently hidden
contacts? Does a common construction change the necessary count?

**Answer:** There is a bound without a partition. It applies after a
specified sequence of common changes. Each clique that certifies refusals
can serve at most a-1 sites, where a is the prohibited order of the other
color. No two of these sites can be the endpoints of a hidden contact.
Every endpoint must receive this service. All but at most b-2 sites must
also receive it, where b is the prohibited order of the selected color.
The two exceptions in this statement concern the order and the stage of
the experiment: the total order must be at least b, and the count applies
after the changes below, not necessarily in the original parent.

## 1. State and experiment

Use the [contact language](contact_language.md) and the [toggle test](profile_toggle.md).
Fix the rule, old sites, labels, order and marks. Let P be a set of h
contacts on n old sites. All assignments on P are legal, agree off P and
give the same legality answers to all permitted adaptive experiments.
Let U be the set of their endpoints and s = |U|. Use any common legal
specified plan of t new sites, possibly empty. Put N = n+t. The children
still agree off P and remain indistinguishable: otherwise first make the
additions, then apply the distinguishing test. No old site can be deleted.

Choose color c of prohibited order b and write e for the color of prohibited
order a. Assume N >= b. Use the following experiment separately for each
choice of c. Do not combine counts from different final states.

Visit each pair outside P whose common color is e once in a specified order.
Request an undirected toggle. Keep each accepted change. The hypotheses and
previous answers specify these requests. They do not require the observer
to read a contact. All assignments give the same answers. A refusal can
only result from a prohibited c clique. It remains a refusal because no
later step removes a c contact. Thus at the end every remaining e pair
outside P would be refused. Call the set of these pairs F. This is a set
at the end of this experiment, not a claim of permanent immobility.

## 2. Common certificates

Use the final assignment with all of P colored e. For each xy in F, a
refusal gives a c clique D of order b-2 with c contacts to x and y. All
these c contacts, including those within D, are outside P. They therefore
hold for every assignment. Call D a certificate. Define S(D) to consist of
the sites outside D with c contacts to all of D in this same assignment.

Every pair of sites in S(D) belongs to F. To prove this, use the other
extreme assignment, with all of P colored c. A c pair in S(D) would now
complete a prohibited clique with D. Thus all these pairs have color e
even in that assignment. In particular none belongs to P. Legality gives

    |S(D)| <= a-1.

One certificate serves exactly the pairs within S(D). It therefore serves
at most binomial(a-1,2) refusals. This is a bound on the use of one actual
set D, not on the use of different cliques that share some sites.

Select any collection of w distinct certificates that covers F. For
example, select one for each refused pair and remove duplicates. No search
for a smallest collection is necessary. The union of the sets S(D) is
exactly the set of sites incident with F, since each selected D serves at
least one pair and every pair of F is covered.

## 3. Why every hidden endpoint needs a certificate

Let I be the sites not incident with F. In the assignment with all of P
colored c, every site of I has c to every other site. F is nonempty:
otherwise all N sites would form a c clique and N >= b.

For any selected certificate D for xy, **every site of I belongs to D**.
Indeed, a site of I is not x or y. If it were absent from D, it would
complete the prohibited c clique with D and x in the all-c assignment on P.
Thus |I| <= b-2. Also no hidden pair has both ends in I, because D contains
only common c contacts.

Suppose uv belongs to P and u belongs to I. If v is not in I, take a
certificate for a pair of F incident with v. It contains u and has common
c contacts to v, contrary to uv in P. If v is in I, the preceding paragraph
already excludes uv. This proves I is disjoint from U.

There is a further restriction on reuse. For uv in P and any selected D
with v in S(D), there must be a site z in D with uz in F. Indeed u cannot
belong to D because v has common c contacts to D. If u had c to all of D
in the all-c assignment on P, then D with u and v would violate the rule.
Thus some uz remains e in that assignment, as claimed. In particular the
sets of F-neighbors of u and v are incomparable by inclusion: z is a
neighbor of u but not of v, and exchanging the endpoints gives the reverse
difference. This is a restriction on the contacts themselves, not a count.

## 4. The count and simultaneous additions

Let chi(P) be the least number of classes needed to partition U so that
no class contains both ends of a pair of P. Take chi(empty) = 0. Assign
each endpoint to one selected S(D) that contains it. The preceding results
give, for every such cover,

    w >= max(chi(P), ceil(s/(a-1)), ceil((n+t-b+2)/(a-1)),
             ceil(|F| / binomial(a-1,2))).

In particular, h <= binomial(s,2), so at fixed a an increasing number of
hidden contacts requires an increasing number of distinct certificates.
For disjoint hidden contacts s = 2h. For arbitrary P the class restriction
also gives h <= binomial(s,2) minus the sum of binomial(class size,2) over
the assigned classes. These counts concern certificates for refusals on
pairs **outside** P. Toggling a pair of P itself always succeeds.

Equivalently any common plan of t sites must permit a final cover with

    n+t <= (a-1)w + b-2.

This is a necessary cost for that child, not an upper bound on extension
height from the parent cover. The child can supply new certificates, and
the experiment on it can give different answers from that on the parent.
If a varies, the number of endpoints that one certificate can serve can
also vary. Neither count establishes or excludes joint unboundedness.

## 5. Recovery and scope

For each specified accepted toggle the source is a legal full state with
legal toggled state. The target is that toggled state. Fwd and Rev toggle
the same pair. Rev(Fwd(x)) = x because the bit changes twice. Conversely
Fwd(Rev(y)) = y for every admitted target for the same reason. A refusal
is the identity in both directions. Reverse the accepted requests in
reverse order using the specified requests and observed answers, not a
copy of the parent. The final graph alone need not identify the route.

For each ordered addition the source includes the legal chosen row, label
and marks. The target is the ordered child with that last site. Reading its
row and data and removing it recovers the exact source. Conversely appending
the recovered data to the prefix recovers the exact child. Undo later
changes first. Both checks preserve the rule, old labels, order, marks and
all unaffected contacts. The choices of assignments and certificates are
proof comparisons, not changes of state. These are prose proofs, not Agda
theorems.

**Unanswered:** Can the certificates for both colors be constrained in a
single state, or can common additions supply enough new certificates for
both the number of independent hidden contacts and the extension height
to grow without bound as the rule varies?
