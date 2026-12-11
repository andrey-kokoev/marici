# Six logical ports: exact encoding and a counterexample to fixed occupancy

## Question:

Can six typed ports retain the joint-input Ramsey clauses and the two alternatives needed for neutrality?

## Answer:

Yes as typed collections of evidence records, with the original clauses retained. No as a requirement that every source has exactly one proof, one refutation, and one neutral outgoing partner among unassigned edge variables.

## 1. Keep the types separate

Fix an old legal graph G. An attachment configuration is a partial assignment p to variables r_i, where r_i states that the proposed new vertex is red-adjacent to old vertex i. The target is an unassigned variable r_j.

A response record has fields

    (G, source condition p, target r_j, response kind, evidence).

This is not an ordinary edge between two old graph vertices. A source may involve multiple signed variables together. Each source condition remains one retained conjunction; its conjuncts are not separate sufficient causes.

The three evidence types are:

- proof: F_G AND p has at least one model, and entails r_j;
- refutation: F_G AND p has at least one model, and entails NOT r_j;
- neutral: two full models of F_G AND p, one with r_j true and one with r_j false.

Index one response record by its source to obtain an outgoing record and by its target to obtain an incoming record. These are two indexes of the SAME record, not separately guessed relations. Incoming and outgoing indexes are typed: contexts and target queries are not silently identified as one vertex type. An inconsistent source is a separate obstruction, not a proof/refutation response.

A six-port display can use three incoming collections and three outgoing collections. Empty collections and multiple records must be allowed until a stronger source law is proved. This does not establish a homogeneous three-in/three-out graph.

## 2. Exact attachment clauses

For every old red edge ij retain

    NOT r_i OR NOT r_j.

For every old blue triangle ijk retain

    r_i OR r_j OR r_k.

The conjunction F_G is necessary and sufficient for a legal attachment. Every new forbidden clique contains the added vertex and has exactly one of these forms.

The original clauses must remain in the packet. A list of a few propagated responses alone is not asserted to describe all legal completions. Recovering the clause packet recovers the extension predicate exactly; no claim of completeness for local propagation is needed.

## 3. Concrete carrier

Old vertices: 1,2,3,4. Old red edges: 12 and 23. All other edges are blue. The only old blue triangle is 134. Thus

    C12 = NOT r1 OR NOT r2,
    C23 = NOT r2 OR NOT r3,
    C134 = r1 OR r3 OR r4.

For incoming evidence about the fixed target r1:

| Response | Retained context | Evidence |
|---|---|---|
| proof | NOT r3 AND NOT r4 | C134 forces r1; C12 then forces NOT r2. Full red-neighbor set {1}. |
| refutation | r2 | C12 forces NOT r1. C23 forces NOT r3; C134 forces r4. Full red-neighbor set {2,4}. |
| neutral | NOT r2 AND NOT r3 AND r4 | Models with red-neighbor sets {4} and {1,4}. |

### The joint input cannot be split

NOT r3 alone does not prove r1: model {4} satisfies it and has r1=false.

NOT r4 alone does not prove r1: model {3} satisfies it and has r1=false.

Their conjunction DOES prove r1 by C134. Thus replacing the two-input proof record by two unary implication arrows loses the actual rule and introduces false implications.

## 4. Test the outgoing ports

Use the partial source p: r1=true. Simplifying the three clauses leaves

    NOT r2,

with r3 and r4 free. Its exact completion family is

    {1} union T, where T is any subset of {3,4}.

This is obtained by substitution, not by a search. On the unassigned positive edge variables, its outgoing records are:

| Port | Targets | Evidence |
|---|---|---|
| proof | none | No unassigned variable is always true. |
| refutation | r2 | C12. |
| neutral | r3, r4 | For r3 use {1} and {1,3}; for r4 use {1} and {1,4}. |

The occupancy is 0,1,2, not 1,1,1. Both neutral variables can vary independently here, as the full residual formula shows. Separate neutral witnesses do not imply such independence in general.

Use instead source q: r2=true. Substitution forces r1=false and r3=false, then r4=true. The only completion is {2,4}. Its outgoing occupancies are 1,2,0:

- proof of r4;
- refutation of r1 and r3;
- no neutral unassigned target.

One could manufacture proof targets such as r1 itself or arbitrary tautologies, but that would change the fixed target domain and would not explain attachment choices. An outgoing refutation of r2 is already a proof of NOT r2; counting both as separate occupied ports would duplicate the same evidence under different target conventions.

## 5. Conclusion

The six-port IDEA works as a typed organization of evidence, provided it retains:

1. complete source contexts;
2. target identities and polarity conventions;
3. the original clauses;
4. opposite-valued completion witnesses for neutrality;
5. empty and multiple-record ports;
6. an explicit obstructed-source state.

Exactly one incoming and one outgoing partner of each kind is not implied by these Ramsey rules. Consequently the permutation-circuit conclusion from that stronger premise cannot yet be used.

The labels 1,2,3,4 in this example name OLD RAMSEY VERTICES. They are not identified with the four generator labels of the antipodal subset model. That identification is a further obligation.

## Verification scope

All claims follow from the three displayed clauses by direct substitution. No graph generator, SAT solver, independence checker, permutation search, or certificate search was run. The companion HTML page displays these fixed derivations and lets the reader expand their evidence; it does not compute new solutions.

## Unanswered:

Can the actual native carrier realize these typed evidence records and compose them without losing their joint-input dependencies? A successful bridge must preserve the attachment predicate, not merely match the number of displayed ports.
