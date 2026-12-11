# Root-growth patterns: quantified claims and attempted refutations

Parent: ROUTE-EXTREMAL and ROUTE-GROWTH. Follow-up to [the order table](ramsey_order_root_contact_counts.md) and [local/global excess](ramsey_four_cycle_excess_local_and_global.md).

Use ε_v for four-cycle excess, to avoid collision with the net's E_K (maximum exterior size). For C_v=V−N[v], let h=|C_v|, m_v(w)=|N(v)∩N(w)|, T=Σm_v(w), Q=Σbinom(m_v(w),2). Write T=qh+r and L=h binom(q,2)+rq. Then ε_v=Q−L. At a degree-K root set D_v=Σ_{u∈N(v)}(K−deg(u)), so T=K(K−1)−D_v. Put f(K)=(K−5)(K−4)+2.

All stored graph6 witness status and known Ramsey maxima are existing inputs. The new measurements below count neighbors and common neighbors only; they are not fresh independence checks, catalogue completeness checks, searches for graphs, or nonexistence certificates.

## EXTREMAL-22 — Root size and first-moment corrections determine excess (refuted)

Claim: among extremal rooted graphs, equal N,K,d(v),h,T imply equal ε_v. This makes precise a correction based only on root size and total contacts; adding D_v adds no information when d(v)=K.

In the first stored order-17 graph, roots 3 and 4 both have d=5, h=11, T=20, D=0. Their excesses are 2 and 3 respectively (Q=11 and 12; L=9). Thus even the same extremal graph has two roots with all these corrected inputs equal and different excess. A growth law must retain additional contact information or restrict the transported roots; this does not refute such a restriction.

## EXTREMAL-23 — Every extremal graph has a degree-K root with ε=f(K), for K≥5 (refuted)

This lets the root be chosen, but not the extremal graph. Use record 6 of `research/chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6`:

    Ps`A?WIDGeCdGsQEKK?oLL_O

It has one degree-four vertex and sixteen degree-five vertices. Among the latter, twelve roots have ε=1 and four have ε=3. None has f(5)=2. Thus the quadratic sequence cannot be recovered in every extremal graph merely by choosing another degree-K root. The weaker assertion allowing a different extremal graph is not refuted.

## EXTREMAL-24 — Some nested rooted extremal representatives follow the quadratic excess law (open)

Claim: there exist rooted graphs (G_K,v_K), for all K≥5, with |G_K|=M_K, α(G_K)≤K, d(v_K)=K and ε(v_K)=f(K), together with induced embeddings G_K→G_(K+1) carrying v_K to v_(K+1). Exactly one new neighbor of the retained root is then added at each step.

The sampled order-17,22,27,35 witnesses supply the desired individual excess values 2,4,8,14, but no compatible chain of these roots has been established. The order-39 sample supplies 22, but its extremality is not established because M_9 may be 40. EXTREMAL-23 does not refute this existential selection. Neither does selecting unrelated roots with different excesses.

For an actual induced extension with one new root neighbor a, let B_K=Σ_{w∈C_K∩N(a)}m_v(w) and F_K=Σ_{new core z}binom(m'_v(z),2). Then ΔQ=B_K+F_K exactly. The conjectured increment requires B_K+F_K−ΔL=2(K−4). The full contacts of a, the newly added core vertices, and the embeddings are missing data; numeric row differences do not supply them. This claim strengthens the nested-representative conjecture over K≥5. No general proof or counterexample has been obtained.

## EXTREMAL-25 — Every extremal graph has a degree-K root with zero neighbor-degree deficit (refuted)

Use order-22 record 18 of `research/chatgpt/ramsey/pauli-realization-catalogues/r37_22.g6`:

    U??GjO@?kAe@GaPAHAD?a_hGSaooEQPKao`_pD?_

This stored extremal graph has eight degree-five and fourteen degree-six vertices. Among its degree-six roots, two have D=1, ten have D=2, and two have D=3. None has D=0. The zero deficits in the selected order-17 and order-22 rows are therefore choices of representatives/roots, not compulsory extremal features. Existence in some representative at a given K is a weaker statement.

## EXTREMAL-26 — The order-35 cyclic action and triangle exclusion force the missing three-contact class (refuted)

Exact claim tested: every symmetric eight-element connection set S in Z/35 invariant under multiplication by 11 and −1, whose Cayley graph is triangle-free, has no nonneighbor w with |S∩(w+S)|=3.

The known witness uses S={±1,±11,±16,±7}, with nonneighbor histogram a_1=8,a_2=12,a_4=6. Replace only the final orbit by ±14:

    S'={±1,±11,±16,±14}.

The graph remains 8-regular and translation-invariant. Since 11 has order three, multiplication by 11 and −1 gives the same cyclic group of order six. Both the six-element unit orbit and the two-element nonunit orbit are invariant. The sum of two elements of S' is never in S', so the graph is triangle-free. Its nonneighbor histogram is

    a_0=6, a_1=2, a_2=6, a_3=6, a_4=6.

Thus the group action and triangle constraint do not force a_3=0. This is NOT another extremal (3,9) graph: vertex 4 has no neighbors in S', so S'∪{4} is an independent nine-set. The independence bound rejects the alternative. In this specific two-choice orbit comparison, it selects the known orbit ±7 over ±14. That is a restriction from independent sets, not a consequence of cyclic symmetry alone.

## What survived

The quadratic law is not a universal root statistic, not repairable by first moments, and not attainable by selecting a root in every extremal graph. A compatible existential growth chain remains open. Zero deficit is also not compulsory. The missing three-contact class is not forced by the cyclic action alone; the competing orbit choice fails an explicit independent-set test. These conclusions separate observed numerical patterns, symmetry constraints, and actual Ramsey restrictions.
