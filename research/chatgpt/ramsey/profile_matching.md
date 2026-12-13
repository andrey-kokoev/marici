# Matching contacts between copies

**Question:** Can copies keep independently hidden internal contacts if
both colors occur between each pair of copies?

**Answer:** Not by the following matching construction. The result allows
arbitrary internal states. It does not exclude all uses of both colors.

## Construction and result

Use m >= 2 parts of n >= 2 sites each. Select a color c. Write b for its
prohibited order. Between each two parts, the c contacts form a perfect
matching. Thus each site has exactly one c contact to each other part.
All remaining contacts between parts have the other color. The matchings
can differ. Assume m <= b-1.

Compare two legal states that differ only at p = uv in part A. Use H for
the state with p of color c and G for the other state. Keep the rule,
labels, order and marks fixed. Use the [undirected tests](profile_toggle.md).

- If b >= 4, the observer can expose p. No other internal pair needs to
  admit a change. Only if mn < b does the proof need a plan test.
- If b = 3, there are two parts. The observer can expose p if the pair of
  matched sites in the other part has the opposite color to c in both
  states. Thus p and its matched pair cannot be independently hidden.

In particular, give the sites of each copy the same list of position
labels, with distinct full site labels. Match equal positions between
copies. A position across all copies gives a c clique of order m. Thus
legality itself implies m <= b-1. For every rule, this construction fails
to preserve even one independently variable internal contact repeated at
the same positions in all copies. For b = 3, set the second copy's pair
to the opposite color before comparing the two assignments at p.

## Two facts for b >= 4

A c-step is an undirected toggle from the other color to c on a known
common pair. It cannot create a violation of the other color. The two
hypotheses specify the steps. The observer need not read any contacts.

1. While the matchings are unchanged, a c clique containing two sites of
   one part cannot meet another part. Thus we can prepare internal c edges
   by checking only their own part.
2. Let x and y be in distinct parts X and Y and not matched to each other.
   Consider a c clique of common c neighbors of x and y before any changes
   between parts. If it avoids X and Y, it has at most one site per other
   part, hence at most m-2 <= b-3 sites. If it contains a site z of X, it
   cannot contain a site outside X: that site would have to see both x
   and z in c. In X only one site matches y. Thus the clique has size at
   most one in this case. The same argument applies to Y.

Consequently, after internal preparation, we can try to give color c to
all remaining pairs in a set S of size b except p, where S contains p and
only changes between parts remain. In G any new prohibited clique must
use a changed pair xy. Its sites outside S are common neighbors as in
fact 2, because no changed contact meets the outside. We will check the
possible inside sites in each case. A clique entirely in S fails in G
because p is missing. If G accepts every step, H must refuse a step by
the time S is complete. This is the [one-color test](profile_distance.md).

## A second part with at least b-2 sites

Suppose n >= b-2. Choose a second part B. Prepare a c clique Q of order
b-2 inside B. To do this, try to fill a chosen set of that size with c
edges. On the first refusal, use the b-2 common c neighbors that form the
obstruction instead. They lie in B by fact 1. Both states give the same
answer. The two hypotheses specify a witness, so the observer does not
need a report of the reason for refusal.

Let u' and v' in B match u and v. If either matched site is outside Q and
has c to all of Q, insert it in Q and remove a site other than u' and v'.
Such a site exists because |Q| >= 2 and a matched site is absent. Repeat
until no such insertion is possible. Each insertion increases the number
of matched sites in Q. This selection changes no contact.

Use S = {u,v} union Q. Suppose a new prohibited clique in G has an outside
site z. Its inside sites include a changed pair from A to B. It can use
at most one of u and v.

- If z is not in B, it sees at most one site of Q in c. Thus at most two
  inside sites are possible. Fact 2 permits at most b-3 outside sites.
- If z is in B, fact 2 permits only one outside site. To reach b, z must
  see one endpoint and all of Q in c. Then z is u' or v', contrary to the
  selection of Q.

Neither case reaches b. This proves exposure.

## Smaller parts

Suppose n < b-2. If mn < b, give every old pair except p color c. Both
states pass. Test b-mn additions with every new contact c. Only G passes.

Otherwise fill each part with c contacts except for p. Fact 1 and n < b
permit every step. Select b sites for S. Start with the whole of A, take
as many further whole parts as possible and finish with at most one
partial part. Make the changes between parts in S as above.

For a new prohibited clique in G let d > 0 count its sites outside S.
If d >= 2, fact 2 puts all those sites outside the parts of a changed
pair. They occupy different parts, because each sees the same endpoint
in c. No inside site of the clique can be in a part occupied by an outside
site: another outside site would have two c contacts to that part. At most
one inside site per remaining part is possible. The total is at most m < b.

If d = 1, the outside site must see at least b-1 sites of S in c. It misses
at least n-1 sites in each whole part. For n >= 3 it misses at least two.
For n = 2 there are at least two whole parts since b >= 4. Again it misses
at least two. Thus G accepts all steps.

## Triangles

Let b = 3. Now m = 2. Suppose u'v' is not c. Toggle vu' to c. In H the
sites u,v,u' give a prohibited triangle. In G the only possible common
c neighbor in A is u, excluded by p. The only possible one in B is v',
excluded by u'v'. Thus G accepts. This argument does not assume that the
observer can choose a direction for the toggle.

## Scope and recovery

For b >= 4 the only use of the bound on m in the large-part case is fact
2. Thus for n >= b-2 and any m, concealment requires the following for
**each** second part B: some unmatched pair from {u,v} to B must have a
common c clique of order b-2 in the other parts. Those sites must occupy
b-2 distinct parts. Otherwise the same preparation and proof work. This
is a necessary condition, not a construction.

The tests use only specified toggles and, for mn < b, a read-only plan.
A successful toggle and its inverse change the same bit. Hence R(F(x)) = x
and F(R(y)) = y on the corresponding legal states. Refusals and plan tests
leave all data unchanged. Undo successful steps in reverse order. Both
round trips preserve the other contacts, labels, order, marks and rule.
No original site is removed. These are prose proofs, not Agda theorems.

**Unanswered:** Can other patterns of contacts between parts permit both
unboundedly many independently hidden contacts and unbounded simultaneous
additions as the rule varies? The result does not exclude hidden contacts
between parts or general matchings with m >= b.
