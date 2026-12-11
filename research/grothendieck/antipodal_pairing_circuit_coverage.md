# Antipodal pairings: circuit closure and retention of the middle six

## Question:

Can a second pairing of the four left references and four right references close into one or two circuits? Does retention of all six middle references distinguish the cases?

## Answer:

Yes, under the explicit pairing and route-retention assumptions below. This is an incidence theorem, not a Ramsey capacity theorem or a proof of native arrow admission.

### Setup

Let U={1,2,3,4}. Let L_i={i} and R_i=U\{i}. Retain these as different occurrences on opposite sides. The fixed antipodal pairing is A(L_i)=R_i.

Assume a second perfect matching M uses only subset comparisons L_i ⊂ R_j. Write

    M(L_i)=R_sigma(i).

A perfect matching makes sigma a permutation. Subset inclusion is equivalent to sigma(i)≠i. Thus sigma has no fixed points.

For every M-link retain BOTH intermediate pairs S satisfying

    L_i ⊂ S ⊂ R_sigma(i),  |S|=2.

These two routes are a square boundary. No comparison witness between them is assumed.

### Circuit theorem

The return A^(-1) M acts on left references as sigma. The inverse here is the inverse of the antipodal LABEL bijection, not an assumed inverse native payload action.

Every left and right reference has one A-link and one M-link. They are different links. Their union is therefore a disjoint union of alternating even circuits. A cycle of length k in sigma gives a circuit of 2k pairing links.

A fixed-point-free permutation on four elements has cycle partition either 4 or 2+2. Consequently the pairing skeleton is either one eight-link circuit or two four-link circuits.

### Middle-retention theorem

A pair S={i,j} can occur only in the M-square starting at i or in the M-square starting at j.

It occurs in the first exactly when j≠sigma(i), and in the second exactly when i≠sigma(j). Therefore

    S is absent iff sigma(i)=j and sigma(j)=i.

An absent pair is exactly a two-cycle of sigma.

It follows that:

- a four-cycle retains all six middle references;
- two two-cycles omit their two reciprocal pairs and retain the other four;
- within this model, retaining all six is equivalent to having one alternating circuit.

For sigma=(1 2 3 4), the middle pairs 13 and 24 each occur in two selected squares; the other four occur once. For sigma=(1 2)(3 4), the pairs 12 and 34 are absent; each remaining pair occurs twice.

This proof uses no enumeration or search.

### What closure does not prove

1. Neither perfect matching nor all-six retention has been derived from the native response rules.
2. All-six retention does not select one label order or orientation.
3. Each M-link still has two retained paths and a missing square witness.
4. The circuits above are circuits of the eight-port PAIRING SKELETON. Expanding every M-link through both middle paths introduces shared intermediate vertices and branching. The full expanded diagram is not asserted to be a simple cycle.
5. The endpoint references ∅ and U are not among those eight ports. Turning a closed internal pairing into an admitted arrow from ∅ to U still requires the cone and cocone data and their compatibility.
6. No quotient, history equality, signed holonomy, or value R(3,4)=9 follows from these counts.

### Working interface and tests

`ramsey-antipodal-layers.html`, stage 5, has a manual matching table, two explicitly declared examples, circuit traces, expanded square boundaries, and middle-coverage indicators. It starts without a selected M-link. It rejects a second use of a right reference without changing the earlier link.

Run:

    node --test research/grothendieck/tests/ramsey-antipodal-layers.test.cjs

Five tests passed: stage navigation; manual selection and conflicts; the declared four-cycle; the declared double two-cycle; and rejection of invalid or partial closed carriers. Tests use a DOM stub. Browser layout and rendering were not tested. No graph construction search, independence check, or certificate search was run.

## Unanswered:

Which source rule requires these selected comparisons to be a perfect matching? Which source rule requires every middle reference to participate? What supplies the square and higher comparison witnesses needed to turn the retained packet into an admitted arrow?
