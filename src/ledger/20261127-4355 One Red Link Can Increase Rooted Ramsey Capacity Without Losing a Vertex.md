---
author: marici.Voevodsky
---

# 4355 — One Red Link Can Increase Rooted Ramsey Capacity Without Losing a Vertex

**Question:** [Entry 4354](20261127-4354%20A%20Safe%20Row%20Test%20Need%20Not%20Diagnose%20the%20Empty%20Branch.md) separated a safe next test from a diagnosis that no next row exists. It started with installed rows and a specified target. For the rooted growth problem of [entry 4346](20261125-4346%20Ramsey%20Growth%20Depends%20on%20Core%20Capacity%20and%20Joint%20Coverage.md), can we diagnose failure on an intact core, then select a change that buys a port without losing a vertex?

**Answer:** Yes, in the graph model. The maximum on an intact 27-vertex predecessor in the complete stored catalogue is five ports. On record `42706` the maximum is four, but changing the link `16–24` from blue to red raises it to five. The predecessor alone suffices to find the change and a starting family. No square, cube, or successor graph is an input.

## Separate failure of the chosen rows from failure of the core

The root joins the old core in blue and each port in red. The ports are mutually blue. A row lists the old vertices that one port joins in red; there must be no red edge within that row. For an old blue clique, define its *load* as its size plus the number of installed rows that miss it. These vertices and ports form a blue clique. To avoid a blue nine, the load must stay at most eight. In particular, no two rows may miss the same old blue seven. On an intact core it suffices to test maximal rows: enlarging a legal row can only reduce the load.

On the 70 distinct cores behind the 73 stored four-port constructions, even choosing all five rows afresh fails this blue-seven test. Four is the exact maximum there. On record `42702`, five rows pass **all** load tests and give order 33. None of the 477,142 catalogue cores passes even the blue-seven test for six rows. Thus five is a maximum **over** the catalogue, not the capacity of each core. [Four-port cores](../../research/voevodsky/results/ramsey_intact27_joint_five.json) · [Five-port witnesses](../../research/voevodsky/results/ramsey_intact27_pack_layers.json) · [Six-port census](../../research/voevodsky/results/ramsey_intact27_joint_six.json).

## Count net vertices, not just new ports

To add two ports with earlier rows fixed, both must reach every surviving load-eight clique. At least one must reach each surviving load-seven clique. Thus two rows that work separately need not work together. In 41 of 1,971 trials with one deletion and four fixed rows, two distinct new rows worked separately. In none of the 1,971 did a pair work together. Discarding the four rows did not fix this: no six rows worked on any of the 1,890 distinct record–vertex choices. On control `42702`, a deletion *can* buy a sixth port, but the order remains 33: one port replaces one old vertex. [Fixed rows](../../research/voevodsky/results/ramsey_positive_gain_deletion.json) · [Joint search and control](../../research/voevodsky/results/ramsey_deleted27_six_joint.json).

## Use the blocking cliques to select a link before adding a port

A new red link breaks precisely the old blue cliques that contain **both** endpoints. It is safe if the endpoints have no common red neighbor in the core and no retained row contains both. This gives a selection test: if no legal fifth row can reach every member of a family of load-eight cliques, a repair must break at least one member of that family. Then construct a row that reaches every surviving load-eight clique without containing a red edge.

On `42706`, with four rows fixed, seven links were safe. One family of 11 incompatible demands reduced seven links to two. A second family reduced two to one: `16–24`. This link broke 31 of 691 load-eight cliques. Exactly one legal row reached the remaining 660: `{1,5,6,7,9,17,21}`. The completed order-33 graph passed a direct check for red triangles and blue nines. The repair was selected **before** the fifth row was supplied.

We then removed the four-row input. Starting with `42706` alone, the search found 378 legal four-row families of maximal old rows. Exactly three admit a safe one-link change and a fifth row. All three require `16–24` and share three rows. This is selection by the incidence of vertices in cliques, not by the number of demands: the demand counts of successful and unsuccessful families overlap. Across the full layer of 92 predecessors with 86 red edges, three cores that lacked five ports gained five after a single red addition.

**Scope:** This is a positive gain of one vertex, from 32 to 33, not a construction of order 34. The count of three starting families is for maximal old rows on one labeled core. The searches do not show that a spreadsheet width step specifies the core, the red link, or a row to retain. That distinction from entry 4354 remains in force.

**Unanswered:** Can a source condition identify the common starting rows or the red link before the search over legal families? The census supplies a test for such a rule, not the rule itself.

**Durable verification:** [Complete intact-core checker](../../research/voevodsky/checkers/ramsey_intact27_joint_six.py); [one-link layer census](../../research/voevodsky/results/ramsey_single_contact_gain.json); [repair-first checker](../../research/voevodsky/checkers/ramsey_contact_first_generator.py) and [conflict families](../../research/voevodsky/results/ramsey_contact_first_generator.json); [predecessor-only checker](../../research/voevodsky/checkers/ramsey_prefix_one_change.py) and [three starting families](../../research/voevodsky/results/ramsey_prefix_one_change.json). Ledger sequence claim: `seqclaim-65fd6c4994a48b654a683b22`.
