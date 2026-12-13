# Independent switches for preservation constraints

**Question.** Can one family of constructions express any relation on k free
contacts by changing only the distinctions that must survive?

**Answer.** Yes for k >= 1 with rule [3,2k+3], k new sites and a fixed set
of labeled reference pairs. The proof uses one free contact per new site.
It is not a construction of k free contacts in one incoming row.

## Composition rule

Use Y as the edge color of a simple graph. An independent set is an N-clique.
Take disjoint triangle-free blocks with all contacts across blocks N. Write
alpha_i for the maximum size of an independent set in block i. Prohibit N
cliques of order 1 + sum alpha_i. The union is legal. A subsequent site has
Y-neighborhood S, with S_i its part in each block. Its row passes iff:

1. Every S_i is independent (no Y triangle).
2. In at least one block S_i meets every maximum independent set.

Indeed, each maximum independent set of the union is a union of independently
chosen maximum sets, one per block. It avoids S iff every block supplies
an avoiding choice. This is the only possible N obstruction to the row.
So one block can permit a test of contacts in another block. The rule is
an AND of local safety conditions and an OR of local hitting conditions.

## The switch

Fix labels u,v,w (old) and z (new). The Y edges are uz and vw, plus uw if
the reference bit a is Y, and vz if the free contact x is Y. All others are N.

| a | x | Y graph | independent set meeting all maximum sets |
|---|---|---|---|
| N | N | two disjoint edges | none |
| N | Y | path u-z-v-w | {u,w} |
| Y | N | path z-u-w-v | {z,v} |
| Y | Y | cycle u-z-v-w-u | none |

Each graph has independence number two: the two disjoint edges give an upper
bound, and uv is N. For the matching, any independent selection leaves one
site per edge unselected. For the cycle it lies in one bipartition class and
misses the other. For a path the two endpoints are independent and their
complement is an edge. Thus the switch opens precisely on mismatch.

## A private loss for each word

Fix the order: four marker sites 0,1,2,3, then k triples u_i,v_i,w_i, then
z_1 through z_k. All other marks remain fixed. For each word a form two old
tables with identical triples as above. The marker has Y matching 01,23 on
the left and 02,13 on the right. Use only N between distinct blocks. Each
word x specifies the same sequence of rows for every parent: z_i joins u_i
in Y, v_i in x_i, and every other preceding site in N. Neither a nor the
marker matching occurs in these instructions.

All endpoints have k+1 blocks of independence number two, so [3,2k+3]
applies. Every prefix and parent is legal by restriction. If x=a all blocks
are closed on both sides. Neither endpoint admits a row; both complete
languages consist just of the empty plan. If x differs from a, select any
mismatched block. Add a test site with Y contacts to the two path endpoints
in that block and marker sites 0 and 2, and N elsewhere. On the left the
row passes by the composition rule. On the right 02 gives a Y triangle.
Since k is positive, a mismatching x exists for each a. Its construction
and test together distinguish the original parents. No pair was equivalent
at the start.

Hence d_a merges exactly at x=a. For a desired relation C require d_a for
each a outside C. The solution set is exactly C by the private-loss criterion
in [reverse construction](reverse_construction.md). The empty relation gives
an inconsistent brief. For nonempty C every forced contact has a feasible
witness. No new distinction is created by construction.

## Scope and checks

The graph proof above is mathematical. [SwitchAssembly.agda](SwitchAssembly.agda)
proves the abstract assembly implication given the local closed condition,
a separating probe on mismatch, terminality and transfer hypotheses. It
proves exact selection for decidable relations. It does not instantiate the
graph construction. [check_switch_assembly.py](check_switch_assembly.py)
checks local independent sets and concrete probes for k=1,2,3. These examples
check the implementation, not the general claim.

The same fixed finite rule cannot support unboundedly many distinct free
contacts in one legal table, by the finite Ramsey theorem. The result does
not characterize the relations possible at a given rule or with shared new
sites. This is a forward construction and a language comparison, not an
inverse move. Neither marked-state round-trip law is claimed or checked.
