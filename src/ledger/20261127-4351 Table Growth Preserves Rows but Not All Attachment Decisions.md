---
author: marici.Voevodsky
---

# 4351 — Table Growth Preserves Rows but Not All Attachment Decisions

**Question:** What did we learn after [entry 4350](20261126-4350%20Ramsey%20Array%20Fillings%20Depend%20on%20Boundary%20Order%20and%20Interior%20Orientation.md)? That entry started from a graph-derived array. It showed that two legal colors can have different consequences for a shell, without the shell selecting the color. We now have a forward rule for the distinct Excel rows and a separate graph model in which the builder can decide, **before insertion**, whether a specified attachment works. We can also say when that decision fails to recover the graph that produced it.

**Answer:** Three distinctions changed: the same row need not have the same inherited moves; distinguishing four addresses does not populate four neighborhoods; and predicting an attachment can require less information than reconstructing its parent.

## What grows when the table gains a column?

Remove the two compulsory blue separators from a row with three nonadjacent reds. The remaining blue cells occupy four gaps. At width \(k\) their counts sum to \(k-5\). Increase any one count by one, then identify histories with the same four final counts. This generates exactly the next distinct-row table. At width six the four rows give 16 marked increments but only ten width-seven rows. The six points reached twice form the edge midpoints of a tetrahedron, hence an octahedron. Cyclically moving the insertion seam also generates the rows; identifying final rows up to rotation instead gives too few. Neither operation counts the folded display records.

At each midpoint, the two histories agree on every tested endpoint path probe. But their sets of swaps inherited from the parent are disjoint: a swap can move the original spare blue without having been available to move the newly added one. Marking the last increment recovers that distinction. [Gap coordinates](../../research/voevodsky/checkers/ramsey_excel_gap_tetrahedron.py) · [six marked midpoint tests](../../research/voevodsky/results/ramsey_gap_midpoint_transport.json).

## Where does graph input first enter?

Under directed left/right block transport the fresh width-nine squares and their mirrors recover the six cube faces. Reading corner membership as red adjacency then reproduces the 56 core-to-newcomer links of entry 4348. Neither transport nor the color assignment follows from the display count. On the smaller square constructions the analogous independent-swap rule gets the four anchors right but never the full fourth neighborhood. Combining table overlaps can distinguish four addresses; it does not specify which predecessor vertices occupy them. On the tested predecessors, red contact with a supplied graph square gives four groups **and a no-contact class**. Only two consistent assignments out of 24 work on each tested square. [Cube comparison](../../research/voevodsky/ramsey-excel-directed-block-transport.md) · [fourth-row test](../../research/voevodsky/results/ramsey_excel_fourth_corner.json) · [predecessor group sizes and controls](../../research/voevodsky/results/ramsey_excel_corner_predecessor_readout.json).

## A forward decision and its reverse

In the path model the sites form a red path. Each attached vertex (a *port*) has red neighbors specified by its row. Other port colors must be stated or constrained. Keep the forbidden patterns fixed: no red triangle and no blue seven. Insert a new site blue to every port and red to its path neighbors. Starting from a legal parent, the insertion fails exactly when:

- a blue six avoids the flanks and can join the new site; or
- at an interior gap, a blue five is blue to both flanks. Removing their old red edge then completes a seven **without using the new site**.

The inverse is different. In a legal child, a site blue to all ports can be removed unless closing the path makes a red triangle. At an interior site this happens exactly when the two flanks share a red port. The same set of unoccupied sites can therefore admit different contractions. Identical rows can also admit different insertions: the fewest ports needed for a hidden port-edge color to change the decision are six, five, and four at widths six, seven, and eight respectively, with the forbidden sizes held fixed. [Forward check](../../research/voevodsky/results/ramsey_forward_path_insertion.json) · [inverse check](../../research/voevodsky/results/ramsey_many_port_contraction.json) · [width-eight bound and witness](../../research/voevodsky/results/ramsey_width8_port_min.json).

## Which distinctions does the builder need?

Two minimum five-port repairs can have different degree sequences yet permit the **same complete sequence language** for insertions blue to every port. In one repair the two new red edges share a port; in the other they are disjoint. Even one marked red attachment does not distinguish their next moves. Two marked red ports do: 7 of 100 moves pass for the shared repair and 6 for the disjoint one. Swapping two identical support rows can reverse both signs of an attachment contrast, but cannot turn agreement into opposition. Algebraically the two supplied edge products have grades 2 and 4 in a five-axis port frame. This describes a structural difference; it did not predict the distinguishing move. [Repair orbits](../../research/voevodsky/results/ramsey_port_repair_orbits.json) · [continuation tree](../../research/voevodsky/results/ramsey_repair_next_seam.json) · [two-port comparison](../../research/voevodsky/results/ramsey_two_port_frame.json).

A second gap can sometimes read the color hidden at the first. Construct a probe whose success depends on one edge: arrange that it breaks every competing blue-clique demand, or use a parent clique to prove that some competing edge is already forced red. On 128 held-out row families, the source rules recovered 159 of 267 variable single-edge demands. A later exhaustive test found that **159 was the exact endpoint limit** for that batch. Other gaps raised the limit to 222, with the target gap withheld. The additional 63 are recoverable in the finite census; that is not the same as having predicted all 63 probes. [Frozen-rule comparison](../../research/voevodsky/results/ramsey_forced_edge_transfer.json) · [endpoint limit](../../research/voevodsky/results/ramsey_endpoint_ceiling.json) · [interior limit](../../research/voevodsky/results/ramsey_interior_ceiling.json).

## When one opened edge protects two sets of old vertices

Disjoint support triples on a nine-site path leave three sites uncovered. If just one pair among those sites is adjacent, opening that edge makes all three mutually blue. Four ports avoiding those sites can then supply a blue seven unless a specified port edge is red. Two such witnesses can select the **same gap** and require **different repairs**. For rows `135, 146, 147, 148, 358`, after an initial insertion at gap 1, both witnesses select the old edge 2–3. One includes old site 8 and requires port edge 2–5; the other includes site 7 and requires 3–5. Neither witness includes the second new site. This identifies necessary edits from the parent; competing demands must still be checked for sufficiency.

The restriction on the search matters. Over all 15,504 distinct five-row families at width eight, 12 target readings gave conditional probes. Those are seven family–gap cases, not twelve constructions: in five, both red edges repair old-vertex demands; in two, one protects the old path and the other the new site. Changing the first insertion from after site 1 to after site 4, the same double-witness test found two usable double-old repairs instead of five. [Unfiltered census](../../research/voevodsky/results/ramsey_flank_unfiltered.json) · [clique witnesses](../../research/voevodsky/results/ramsey_conditional_probe_types.json) · [second-chart transfer](../../research/voevodsky/results/ramsey_double_flank_geometry.json).

**Scope:** These are exact row identities, conditional graph constructions, and finite results on stated path-and-port families. They neither select the colored core from Excel alone nor prove a new Ramsey threshold. The shell twist at vertex 10 in entry 4350 was not settled by this branch.

**Unanswered:** In all seven usable double-old repairs across the two tested first-insertion positions, the second gap touches the site added first. Does that contact follow from the construction or from those two charts? More broadly, what source rule selects which graph attachment the table must preserve?

**Durable verification:** The [conjecture net and attempt log](../../research/voevodsky/RAMSEY-RELATIONAL-LIFT.md) distinguish frozen predictions, later diagnoses, and scope. [Parent-side double-witness checker](../../research/voevodsky/checkers/ramsey_double_flank_geometry.py). Ledger sequence claim: `seqclaim-a542f701a2d0f71767bf8a55`.
