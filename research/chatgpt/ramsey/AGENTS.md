# Ramsey work: read this first

Read [the contact language](contact_language.md) before you derive, implement, test or report a result. For the formalized definitions, use [the Agda specification](ContactLanguage.agda) and its imports as the authority. Use these definitions in every research handoff and context summary. After a change, run `agda --safe --ignore-interfaces -Werror ContactLanguage.agda` here. Do not report a prose claim or catalogue result as an Agda theorem.

Before you accept a claim, check these items:

- State the rule, the sites and marks that must remain fixed, and the permitted operations.
- State the scope: one assignment, all assignments, a specified host, a catalogue or all legal graphs. Do not report a failed search as a proof of impossibility.
- Distinguish a numerical residual from the set of legal extensions and the maximum number of additional sites. Do not use “capacity” alone.
- Identify definitions, proved statements and observations. For a condition, state which implications you proved.
- For a proposed move, report both checks below. If a check is missing, mark it as unverified.

## Ramsey moves: required double round trip

Apply this rule to every step and every move, including intermediate steps. State the admitted source and target states. Give the forward move F and the reverse move R. Verify both laws:

- For every admitted source s, R(F(s)) = s.
- For every admitted target t, F(R(t)) = t.

Equality means exact recovery of the full marked state. Check the marks, the ordered sites, the edge colors, and all other state data. Matching counts or recovery up to relabeling is not enough. Do not use an unrecorded choice or a saved copy of the input for the return trip.

Report each law separately. A forward extension, a catalogue witness, or a check of only one law is not a verified move. Carry this requirement and the status of both laws into each research handoff and context summary.
