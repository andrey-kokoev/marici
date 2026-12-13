# Three contacts can change independently and stay hidden during construction

**Question:** Can a contact remain hidden after every legal sequence of
changes if the parent also permits an addition?

**Answer:** Yes. Under [8,3], eight different ordered marked parents accept
the same two incoming rows. Three contacts vary independently among them.
The observer can change any of the three at any time but cannot determine
any of their original colors. This includes experiments that add a site and
then change contacts to that site.

## Observation rule and a general deduction

Keep all old sites, labels, order and marks. Use the undirected toggle in
[profile_toggle.md](profile_toggle.md). It reports success or refusal, not
the source color. Allow fully specified labeled plan tests. Do not allow
inspection of old colors or a request to change only from a named color.

In this model, allowing actual additions and later toggles gives **no more
distinctions** than allowing old toggles and read-only plan tests. To prove
this, keep a record of the current new sites, their complete rows to the old
sites, and their mutual colors. Call this plan P. The observer knows P from
the chosen additions and the successful changes. The old parent K need not
be known. Every legal full state restricts to a legal K.

- For an addition, test the longer plan on K. For a change touching a new
  site, test the plan with that one bit changed on K.
- For an old toggle, first test it on K. If it fails, the full change also
  fails. Otherwise perform it on the old parent in the simulation. Test P
  there. Keep the old change on success. Undo it on refusal.
- To undo the last addition, read its current row from P and drop that site
  from the record. This operation never removes an original site.

Each simulated answer agrees with the full operation because the parent and
P specify every contact. Induction gives the claim for adaptive experiments.
The reverse inclusion holds because read-only tests are still available.
This deduction uses no bound on the number of additions. It does not allow
free inspection of contacts outside the record.

## A finite certificate under [8,3]

Use record 246831 (counting from zero) in
[r38_27.g6.gz](pauli-realization-catalogues/r38_27.g6.gz). The
[standalone checker](check_profile_live.py) includes the graph6 string.
Edges are N. Define the parents on labels 0 through 26 except 4 in increasing
order. This defines the input; it is not a deletion in an experiment. Fix
the labels of the following pairs as marks in every state:

| Function | Pairs | Initial colors |
|---|---|---|
| Hidden | (3,24), (7,13), (10,23) | Any of the eight assignments |
| Control construction | (5,20), (22,26) | Both Y |

Use the record for every other pair. Call these other contacts fixed. The
term refers to their proved behavior, not to an extra restriction on probes.

### Exactly five pairs can change

For the test against a Y eight-clique, set all five pairs to Y. The largest
Y clique has seven sites. For the test against an N triangle, set all five
to N. The largest N clique has two sites. Thus all 32 assignments are legal.
Every step between assignments that differ in one bit is legal.

Each of the 237 fixed Y pairs has a common neighbor by fixed N contacts.
Changing it creates an N triangle. For each of the 83 fixed N pairs, six
other sites form a fixed Y clique and have fixed Y contacts to both ends.
Changing that pair creates a Y eight-clique. These witnesses do not use any
of the five variable contacts. Thus no legal route leaves the 32 assignments.

### Exactly two rows when both control pairs are Y, none otherwise

Let X be the N set of a proposed incoming row. It cannot contain a fixed N
pair. It must meet every fixed Y seven-clique. The checker enumerates all
8,468 subsets with the first property by branching on their least element,
including the empty set. Testing the 224 fixed Y seven-cliques leaves only

    A = {5,12,14,20,22,26}   and   B = A union {8}.

Even if all five pairs are Y, A meets every Y seven-clique. Thus neither
row can create a Y violation for any assignment. The variable pairs inside
either set are exactly the two control pairs. Hence both rows pass when
both control pairs are Y. If either is N, both rows create an N triangle.

Two new sites cannot coexist, even with repeated rows. If their contact is
N, site 5 completes an N triangle. If it is Y, the fixed Y clique on
0,1,2,13,18,24 completes a Y eight-clique. Every longer plan contains a
two-site subplan. This proves equality of all plan answers at matching
control colors, without using a published Ramsey bound.

### What the observer can recover

A toggle of any one of the five pairs always succeeds on the old parent.
Changing the same pair in two parents preserves their color difference.
Every plan answer depends only on the two control colors. Thus each of the
eight initial assignments gives the same answers to every experiment.
Not even the parity of the three hidden colors can be recovered.

Conversely, any two different control assignments can be separated. Apply
the toggles that take the first assignment to (Y,Y), then test A. Only the
first accepts it. Undo the toggles. Thus the 32 parents form exactly four
observation classes of eight, not merely one example of an ambiguous pair.

After appending a site, the control pairs must stay Y. All three hidden
pairs still permit changes. Of the contacts to the new site only the one
to 8 can change, since A and B differ just there. Thus the hidden contacts
stay changeable even in the full extended state. The rows give Y to both
ends of each hidden pair. Opposite row colors at those ends, sufficient in
[profile_recolor.md](profile_recolor.md), are not necessary here.

## Recovery checks and scope

For a specified pair the source and target class consist of full legal
marked states that admit the toggle. F and R toggle just that pair.
R(F(s)) = s and F(R(t)) = t because each bit changes twice and no other
contact, site, order, mark or rule changes. Reverse a route in reverse step
order. Tests and refusals need no undo operation.

For an ordered addition the source contains the parent and the chosen legal
row with the new label and marks. The target is the resulting ordered marked
state. Reading its last row and removing that last site recovers the source.
Appending the row to the prefix recovers the target. To restore the original
addition input, first undo any intervening changes. Reading an altered last
row instead recovers the current row, not its history.

Projection to observation classes has no left inverse. Within the 32 old
states one can select a representative of each class by setting the three
hidden bits to N and retaining the control colors. Projecting this selection
returns the same class. Selecting after projection need not return the same
state.

Run `python -B check_profile_live.py` in this directory. The finite checks
use the Python standard library. The simulation and recovery arguments are
prose proofs, not Agda theorems. No catalogue completeness claim is needed.

**Unanswered:** Can an independently changeable contact stay hidden when
two new sites can coexist, rather than two alternative rows for one site?
