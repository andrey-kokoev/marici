# R(3,4): bind proof, refutation, and neutrality to attachment decisions

## Question:

What can the three logical channel types mean in a Ramsey carrier, without first imposing one partner per port?

## Answer:

Use a retained partial coloring as the source configuration. Use an edge-color assertion as the target proposition. This is a change from treating every logical configuration as a Ramsey vertex; the target type must be explicit.

Let G be a complete legal coloring of old vertices: no red triangle and no blue four-clique. Add one proposed vertex v. For each old vertex x define the Boolean variable r_x: the edge vx is red. Blue means NOT r_x. Unknown is a state of our retained partial assignment, not a third color.

Every obstruction involving v has exactly one of two forms:

1. If xy is an old red edge, a new red triangle is avoided by the clause NOT r_x OR NOT r_y.
2. If xyz is an old blue triangle, a new blue four-clique is avoided by r_x OR r_y OR r_z.

Let F_G be the conjunction of these clauses. An assignment satisfies F_G if and only if it is a legal one-vertex extension. Proof: old forbidden cliques are absent by assumption; every new forbidden clique must contain v and has one of the two stated forms.

For a partial assignment p and an unassigned r_z, require F_G AND p to be satisfiable. Then:

- proof: every satisfying completion has r_z=true;
- refutation: every satisfying completion has r_z=false;
- neutral: some satisfying completion has r_z=true and another has r_z=false.

If no satisfying completion exists, report an obstructed source configuration. Do not call it both proof and refutation. These are semantic definitions; this note does not run a solver or claim a local propagation algorithm is complete.

## Incoming dependencies and outgoing effects

A red old edge xy gives two directions of conditional propagation:

    r_x implies NOT r_y,
    r_y implies NOT r_x.

A blue old triangle xyz gives three two-input propagations:

    NOT r_x AND NOT r_y imply r_z,
    NOT r_x AND NOT r_z imply r_y,
    NOT r_y AND NOT r_z imply r_x.

These are native to the Ramsey forbidden-clique requirements. They show why a logical port cannot generally be one edge to one participant: some proof inputs are jointly required. The carrier is a system of clauses with retained inputs, rather than three permutations of vertices.

Neutrality is not another propagation edge. It retains a pair of admissible completions with opposite target values.

## A small exact example with all three response types

Take old vertices 1,2,3,4, with edges 12 and 23 red and all other edges blue. This old coloring is legal. Its only blue triangle is 134. Hence

    F_G = (NOT r1 OR NOT r2)
          AND (NOT r2 OR NOT r3)
          AND (r1 OR r3 OR r4).

For the SINGLE unassigned target r1, inspect three retained source contexts:

| Source context | Legal red-neighbor sets of v | Response for r1 |
|---|---|---|
| r3=false, r4=false | {1} | proof |
| r2=true | {2,4} | refutation |
| r2=false, r3=false, r4=true | {4} or {1,4} | neutral |

Proof of the first row: the last clause forces r1=true, then the first forces r2=false. Proof of the second: the first two clauses force r1=r3=false, then the last forces r4=true. In the third row every clause holds independently of r1, so both target values are legal.

No context includes its own target value as evidence. The table supplies proof, refutation, and genuine neutrality for one target across three source contexts, not three simultaneous answers in one context.

## Limits on the proposed six-port rule

For a satisfiable source and one fixed target, proof, refutation, and neutrality are mutually exclusive. They are response alternatives, not three simultaneous outcomes.

A source can prove one target and refute another. One target can be proved in one context, refuted in another, and neutral in a third, if those contexts exist. However, Ramsey legality alone does not guarantee all three for every target, nor exactly one incoming or outgoing witness of each kind.

The guaranteed correspondence is therefore:

- Ramsey vertex: an actual participant;
- variable: one attachment edge's color;
- logical configuration: a retained partial assignment together with the old coloring;
- proof/refutation dependency: a clause or a derived consequence with all its inputs;
- neutral response: two opposite-valued admissible completions;
- contradiction: no admissible completion.

These types must not be merged to force a three-in/three-out degree count.

## Unanswered:

Can the proposed six-port carrier encode these joint-input clauses and neutral completion pairs while retaining all participants and constraints? If so, does its composition preserve the exact extension predicate F_G? That is the next bridge to establish before deriving port multiplicities or circuit closure.

No graph search, independence checker, solver, or certificate search was run. The extension equivalence and the four-vertex example are proved directly above.
