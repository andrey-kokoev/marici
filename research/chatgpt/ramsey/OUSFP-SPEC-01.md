# OUSFP-SPEC-01 — Independent Ramsey construction and exclusion

Status: version 1.0 agreed. No procedure pair has been certified. Scope here: finite complete graphs, two link classes, integer targets t = [a,b] with a,b ≥ 2. The index names the objective, not a particular construction.

## Required result

Fix two procedures before choosing t. Build(t) terminates with a complete legal coloring G. Bound(t) terminates with an integer u and a proof that every legal coloring for t has at most u vertices. Prove once for the pair of procedures that |G| = u for every t in scope. Neither procedure receives the other's result, intermediate state, or stopping signal. Definitions and independently established lemmas may be shared. Compare outputs only after both procedures finish. A comparator that can return 'mismatch' does not prove agreement.

## Operational boundary

For each loop, recursion, choice, or imported operation, identify what its indices denote, what data it reads, and what it returns. Use the following rulings on both sides, including proof generation.

| Operation | Ruling | Test |
|---|---|---|
| Construct the parts of one specified object | Admit | Each index names a part to write (e.g. a link, not a candidate coloring). One rule determines its value. |
| Derive a fact that holds for an arbitrary legal graph | Admit | The proof works with stated hypotheses. Double counting and direct inequalities do not require a list of graphs. |
| Check obligations on one specified matrix | Admit | The checks establish a property of that matrix. They do not retry another matrix on failure. A finite-arity loop over tuples of its vertices is not by itself a search over colorings. |
| Make a forced deduction or an explicit assignment | Admit | Derive the value from the facts, or give a rule for the assignment and prove it works. Showing that the other value is impossible is not itself elimination. |
| Split a proof into cases | Admit with proof | A proved partition and an argument for an arbitrary member of each case suffice. The cases must not be a generated census of candidate inputs or completions. |
| Visit, rank, or retry competing solutions | Reject | The indices stand for rival whole or partial colorings, writes, designs, or proofs; the procedure tests them to decide which to retain. Deterministic order, parallel execution, or symmetry reduction does not change the ruling. |
| Eliminate an unknown by combining all competing assignments or constraints for it | Reject | This includes projecting all constraints for each unknown in turn or tabulating all partial solutions in masks, polynomial terms, or dynamic-programming states. A single equation that determines a count is not such a projection. |
| Use a formula, library call, or imported lemma as a selector | Inspect | Expand its contract and dependencies. A proved uniform direct formula can pass. An exact Ramsey oracle, preselected witness, hidden solver, or table of case-specific certificates does not pass. If dependencies cannot be classified, the result is undetermined. |

Size is a separate property. A long construction can be direct. A short program can perform exhaustive search. Passing this boundary does not prove a useful time or memory bound.

## Inputs and evidence

Declare the initial labels, roles, and any update rules used by a procedure. Moving rows and columns with their identity maps must not change a write. A proof that a complete run works may justify a deterministic choice afterward; a separate maximum test at each write is not required. Existing witnesses and exhaustive checks may test a proposed method externally. They do not serve as inputs or as substitutes for the required uniform proof. Check the production of a certificate separately from its verification.

## Audit result

Report each gate separately: target and input provenance; allowed operations; termination; legality (Build) or universal exclusion (Bound); independence; all-target agreement. Reject a candidate for a demonstrated violation. Mark an unproved or uninspected gate as open, not as an impossibility. A candidate passes only if every gate passes. This is a review protocol, not a decision algorithm for arbitrary programs.
