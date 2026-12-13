# Update the restricted partner table

**Question:** Must we recover the private assignment before we add a row?
**Answer:** No. Decode each proposed test from the old table, then take
maximal neighborhoods on the new labels. The update uses the rule, the
labels, the fixed reference data and the specified row. It does not read
private edges. This applies the [masked clique principle](masked_clique.md)
to the [restricted table](partner_future.md), where reference tests omit
the fresh observation sites.

## Decode an exact test

Fix a current partner v. Let K be the legal assigned graph on the passing
side, with old labels L. Write M(c,t) for the maximal common neighborhoods
of permitted passing c-blocks of size t. The empty family and a family
containing the empty set have different meanings. For a fully specified
fresh plan F, check permission on the two reference parents without the
fresh observation sites. Then do the following for every color c of
prohibited order r and every nonempty monochromatic c-subset T of F.
Test a singleton in both colors. Let t = |T| and D be the intersection of
the old c-neighborhoods of its sites.

| t | Requirement |
|---|---|
| 1 through r-2 | Some member of M(c,t) contains D. |
| r-1 | D is empty. |
| r | Reject. Larger sets contain such a subset. |

These tests are necessary. A passing plan restricts to a permitted passing
block on T, so its neighborhood lies below a recorded maximum. The last two
cases exclude a clique with one or zero old sites.

They are sufficient. A prohibited clique must use a fresh site because K
is legal. Take T to be its fresh part. If at least two sites are old, D
contains the entire old part. Any recorded block that covers D would form
the same prohibited clique with that old part. Thus no maximum covers D.
This argument does not require different table lookups to use the same
witness. The plan already specifies every contact. The lookups exclude
violations; they do not supply missing contacts.

## Update

Decode p first. Reject an illegal row, with no child for this partner.
Do not confuse this with a legal child with no further rows. Otherwise:

1. For each c and 1 <= t <= r_c - 2, enumerate c-blocks X of size t with
   all rows to L and all contacts to p specified.
2. Decode the single plan p followed by X using the **old** table. Include
   all monochromatic subsets, also those containing p. At most r_c - 1
   fresh sites occur in this plan. Test both colors with their own orders.
3. For each passing plan, take the common c-neighborhood of X in L. Add p
   to it exactly when every contact from X to p is c. Keep the maximal
   results under inclusion, separately for each color and grade.

The decoder accepts p followed by X exactly when X passes after p. The
computed neighborhoods therefore give the child table. For an unspecified
assignment to the new proposal, repeat for each possible assignment and
retain the child partner labels. A partner that already failed cannot return.

The reference check can also be omitted for pure clique legality when the
tables already impose it, both reference parents are legal, and the fresh
observation sites are simply absent there. A reference violation with two
or more old sites also prevents any permitted block from covering D. The
other two cases are direct. Do not omit a separate check for extra external
constraints on plans that this argument does not cover.

## Why copying the maxima fails [3,4]

Take G with ab=N, H with ab=Y and the observation az=bz=Y. Old labels are
a,b,z. Initially the only maximal N-neighborhood at grade one is abz: a row
with no Y contacts passes. Add p with all contacts N. The new maximal
N-neighborhoods are abz, azp and bzp. Indeed an all-N row would complete
an N four-clique with abp. Each of the three displayed sets works by making
the remaining contact Y. The fourth triple abp cannot work. Thus az and bz,
which were not old maxima, become the old parts of new maxima. Merely adding
p to some of the recorded maxima cannot give the right table.

## Verification

[PartnerUpdate.agda](PartnerUpdate.agda) proves abstract decoding and equality
of the child exposure predicates given decidability, validity and extraction
of a query that no passing plan can realize. The clique argument above
supplies those hypotheses mathematically. Finite maxima are a representation
of these predicates, not a formalized Agda implementation.
[check_partner_update.py](check_partner_update.py) compares a table-only
[3,4] update with direct graph tests on five initial states. This is a finite
check, not a complexity bound. No reversible move is proposed.

**Follow-up:** [Update by operations on maximal sets](partner_sets.md) avoids
a full row enumeration by splitting only excess common contacts.
