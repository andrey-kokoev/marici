# Complementary-support closure: proved lemmas and a partial constructor

Parents: ROUTE-EXTREMAL and ROUTE-GROWTH. These are proved lemmas, not a new conjecture batch. The construction step is a fixed-support normal form, not an attaining Ramsey constructor.

## Setting

Fix a root v with independent arm set A=N(v), and core X=V−N[v]. The full support of x∈X is S_x=N(x)∩A. Assume every S_x is nonempty. This is automatic when |A|=K and α(G)≤K. An available core edge has disjoint endpoint supports. It is complementary if S_x⊔S_y=A and partial-union otherwise.

## LEM-COMP-01 — Complementary edges are triangle-safe

In any triangle-free graph with these full supports, adding a missing complementary edge xy creates no triangle. No arm is adjacent to both endpoints because S_x∩S_y=∅. The root is adjacent to neither. A common core neighbor z would need S_z disjoint from both endpoint supports, hence disjoint from A, contrary to S_z≠∅.

The same proof applies to every core graph whose edges join disjoint supports. Therefore all complementary edges can be added simultaneously, with no new triangles. The nonempty-support assumption matters; an empty-support core vertex could be adjacent to both endpoints.

## LEM-COMP-02 — Complement closure preserves fixed-support existence

Let Z contain every complementary edge and let Cl_A(G)=G∪Z. If G is triangle-free with α(G)≤K, then Cl_A(G) is triangle-free and α(Cl_A(G))≤K. Thus a legal completion exists for specified supports iff a legal complement-closed completion exists.

This is a closure operator on triangle-free graphs with fixed nonempty supports: it is extensive, monotone, and idempotent. It preserves order and full base supports. It need not preserve edge minimality. It cannot make degree exceed K in a legal graph, since the resulting triangle-free graph still has independence at most K.

If f_S is the multiplicity of support S, Z consists of complete bipartite blocks between types S and A\S, with unmatched types left isolated. A vertex of type S consumes f_(A\S) core-degree units in Z. Its remaining upper budget is

    K−|S|−f_(A\S).

A negative value rejects the proposed support system. If the endpoint supports of a missing complementary edge are present in a legal graph, both endpoints have degree at most K−1: adding the edge preserves legality. This is a consequence, not a separately assumed degree reserve.

## LEM-COMP-03 — Proper cuts and whole-core obligations separate exactly

Assume |A|=K. Write the complement-closed core graph as Z∪R, where R contains only partial-union edges. For J⊊A let X_J={x:S_x⊆J}. No edge of Z has both endpoints in X_J, so

    (Z∪R)[X_J]=R[X_J].

The fixed-support completion is legal exactly when:

1. R uses only disjoint-support partial-union edges and is triangle-free;
2. α(R[X_J])≤|J| for every proper J⊊A;
3. α(Z∪R)≤K−1.

Proof: triangle avoidance follows from the support rule and LEM-COMP-01. A set containing v is controlled by (3). An independent core group Y with proper support union J is controlled by (2), and can join at most K−|J| arms. If its support union is all A, it joins no arms and (3) is already stronger than needed. Conversely legality implies (2) by adjoining arms outside J, and (3) by adjoining v.

The root/arm degree bounds and the residual capacities above are useful necessary pruning rules. They do not replace (2) or (3).

### Exact readout for the complementary blocks

Choose one whole side from each complementary block, and retain all vertices of unmatched types. Let W_θ be the retained vertex set. Then

    α(Z∪R)=max_θ α(R[W_θ]).

Every independent set uses at most one side of each complete bipartite block, so it lies in some W_θ. Conversely Z has no edges inside W_θ. This is an exact finite decomposition; it does not assert that the number of choices is small or that R is determined by support-type counts.

## LEM-COMP-04 — One-arm induced growth has an exact transition rule

Retain the old graph induced and enlarge the arm set from A to A∪{a}, with a the only new neighbor of the retained root. For an old complementary edge xy:

- if a touches neither endpoint, xy becomes partial-union;
- if a touches exactly one endpoint, xy stays complementary;
- if a touches both, the extension contains the triangle axy and is illegal.

An old partial-union edge cannot become complementary: its missing old arm labels remain missing in an induced extension. New complementary edges must therefore be retained old complementary edges or involve a new core vertex. A demoted edge may now admit a common core neighbor supported on the new arm, so its former triangle immunity is lost.

## CONSTR-COMP-01 — Complement-closed partial construction

Input: K arms and a multiset of nonempty full supports.

1. Check arm contact budgets (each arm already has the root edge).
2. Install Z, all complementary blocks.
3. Reject negative residual core-degree capacities.
4. Construct R on the remaining available pairs, respecting those capacities and triangle avoidance.
5. Require all proper-cut inequalities in LEM-COMP-03 and the separate whole-core bound.

Steps 1–3 are a deterministic construction/preprocessing step. Steps 4–5 remain the nontrivial completion problem. This is not a proof that a given order is attainable or a compressed decision procedure.

## CONT-COMP-01 — Closure does not preserve every specified induced continuation (explicit counterexample)

At allowance K=3 take root v, arms a,b,c, and core vertices x,y with S_x={a}, S_y={b,c}; leave xy absent. The old graph has edges va,vb,vc,ax,by,cy. It is triangle-free and has independence three: sets containing v use at most v,x,y; after removing v the graph is the disjoint union of edge ax and the two-leaf star centered at y, also of independence three. The missing edge xy is complementary and can be added safely.

Now move to allowance four. Add new root neighbor d and new core vertex z, with edges vd,dz,zx,zy. Without the closure edge xy this is triangle-free. Its independence is at most four because the old graph has independence three and the two new vertices form an edge. The enlarged arm set {a,b,c,d} shows equality.

If closure was applied first, the same prescribed addition creates triangle xyz. Thus closing and then performing this named growth move fails, while growing the unclosed source succeeds. This refutes preservation of every specified continuation, not the existence of some alternative continuation or of an extremal chain. It also shows concretely why zero old contacts from the new arm can expose a formerly complementary edge to a new triangle.

## Actual 17→22 transport counts

Using the prior [explicit constructor](../chatgpt/ramsey/ramsey_quarter_turn_to_bipartite_sector_2026-11-08.md), count old complementary edges at each retained degree-5→6 root. No independence checker or new search was run.

| Retained roots | Old complementary edges | Stay complementary | Become partial-union | New complementary edges |
|---|---:|---:|---:|---:|
| 1,2,3,5,8,10,11,12,13,14,15,16 | 1 | 1 | 0 | 0 |
| 4,6 | 3 | 2 | 1 | 0 |

The demoted edge is (14,15) at root 4, and (13,14) at root 6, in the constructor's labels. Roots 2,3,5 still have excess increments 1,2,3 despite identical complementary-edge counts. Thus the split removes a class of edge-choice variables but does not itself determine the excess increment; partial-union contacts retain relevant information.

## Scope

Complement closure is justified for fixed-support existence and hence for an extremal representative choice. It is not a continuation-preserving normal form for arbitrary induced growth. Its interaction with the proper-cut hierarchy is exact, and its whole-core effect can be written as a finite side-choice decomposition. No new unrestricted Ramsey threshold or attaining mixed-support constructor is claimed.
