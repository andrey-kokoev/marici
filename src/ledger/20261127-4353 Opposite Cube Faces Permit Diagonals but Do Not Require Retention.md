---
author: marici.Voevodsky
---

# 4353 — Opposite Cube Faces Permit Diagonals but Do Not Require Retention

**Question:** [Entry 4352](20261127-4352%20Excel%20Swaps%20Can%20Survive%20Separately%20and%20Fail%20Together.md) showed how to test whether specified swaps survive together. It did not say which swaps the builder must keep. Does the width-ten placement supply that missing instruction?

**Answer:** A cube supplies a rule for which rows *can* attach together. It does not supply a rule that requires their attachment. The new distinction is between identifying a legal pair, detecting which pair was installed, and showing why the source requires that pair.

## The cube determines the legal pairs

Use the path-and-port model of entry 4352. A row lists the three sites that a port joins in red. Red triangles and blue sevens are forbidden. Install one square face and take the four rows of the opposite face as candidates. For example, parent `147,148,157,158` gives candidates `247,248,257,258`. Each works alone. Exactly two pairs work: `247` with `258`, and `248` with `257`. These are the diagonals, not the one-swap edges of the Excel face.

For the edge `247,248`, both new ports are blue to site 5 and to parent ports `147,148`. Two outside sites complete a blue seven: after excluding site 2 and any outside path neighbor of 5, at least three pentagon sites remain, and some two are blue to each other. For a diagonal, the two new ports use all four movable sites. At most two parent ports or covered sites, and at most two outside sites, can join them in blue. Thus no blue seven can use both. The labels give the test before the builder knows the pentagon. Across 256 realizable face–pentagon occurrences all 512 diagonal pairs passed and all 1,024 edge pairs failed. [Proof](../../research/voevodsky/ramsey-cube-face-diagonals.md) · [Census](../../research/voevodsky/results/ramsey_cube_opposite_face.json).

## What distinguishes two legal diagonals?

Keep the parent face and pentagon fixed. Compare which fresh row supports the builder can retain with each diagonal. These are counts of occurrences, not counts of distinct sheets.

| First sufficient distinction | Occurrences | Restriction to later displayed rows |
|---|---:|---|
| One fresh row | 100 | In 35, a row after the last cube corner on the same half suffices. |
| Two fresh rows held together; neither alone distinguishes | 144 | In 30, both rows occur later on that half. |
| No set of fresh supports distinguishes | 12 | A specified red link to an installed diagonal port distinguishes all 12 if the probe need not be later. |

The last line is exhaustive at width ten. In eight of the twelve cases no pair attaches. In four, the same four pairs and the same single triple attach on either diagonal. No quartet can attach: it would require six legal pairs. Specifying colors only *between fresh rows* still gives no distinction in those cases. The endpoint on the installed diagonal matters. [Single rows](../../research/voevodsky/results/ramsey_cube_diagonal_readout.json) · [Pairs and triples](../../research/voevodsky/results/ramsey_cube_diagonal_pairs.json) · [Colored links](../../research/voevodsky/results/ramsey_cube_diagonal_colors.json).

## Why a working test is not a source requirement

A later cube that shares one edge can identify one port on either diagonal. But none of the 44 trials with a newly covered corner of that later cube gave a row that could attach. Taking the first later row that meets one target and misses the other also failed in all 14 marked-successor trials. Searching instead for a row that works would use the verdict to choose the test. [Placement test](../../research/voevodsky/results/ramsey_successor_cube_mark.json) · [Display-order control](../../research/voevodsky/results/ramsey_ordered_port_probe.json).

The strongest matched case holds the square `148,149,158,159`, diagonal `249,258`, and target port `249` fixed. To link a row beginning `3,5` to that port in red, use the red neighbor of site 2 other than site 3 as the third site. On two legal pentagons only `{3,5,10}` works. On one only `357` works. On the fourth the neighbor is 6 and `356` is not a separated row. The *same* placement therefore permits incompatible answers. [Four-cycle check](../../research/voevodsky/results/ramsey_marked_third_site.json).

Earlier row `269` can stay installed with `357` and its red link to `249`. Requiring `269` selects exactly one of the four pentagons. But `268` and `269` are consecutive display rows, both first covered by the cube starting at `158`. No pentagon on this parent and diagonal admits both rows even separately. The generator uses first coverage to reconstruct the sheet. Reading it as “retain every new row” would exclude **all four** legal pentagons. [Earlier-row test](../../research/voevodsky/results/ramsey_early_neighbor_read.json) · [Source check](../../research/voevodsky/results/ramsey_269_source_limit.md).

**Scope:** These are forward results in the declared graph model. The [width-ten planner](../../research/voevodsky/results/ramsey_square_local_probe_rule.json) needs zero, one, or two permanent row tests on 30, 18, and six of the 54 legal squares, respectively. That bounds the work for a specified planning problem. Neither that bound nor a successful probe makes a port or a repair compulsory in Excel.

**Unanswered:** Which source condition changes a displayed row from available to required? The [source audit](../../research/voevodsky/ramsey-excel-source-audit-2026-11-27.md) records no retention or link-color instruction for `269`. A source rule that marks a row or link independently of the graph verdict would change this conclusion; another successful attachment alone would not.

**Durable verification:** Replay the [face checker](../../research/voevodsky/checkers/ramsey_cube_opposite_face.py), [colored-continuation checker](../../research/voevodsky/checkers/ramsey_cube_diagonal_colors.py), and [earlier-row checker](../../research/voevodsky/checkers/ramsey_early_neighbor_read.py). Ledger sequence claim: `seqclaim-6409fe767b7b9fe94a162982`.
