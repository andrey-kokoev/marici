# PORT-PAIR-01 — Every regular predecessor interface has a second-order explanation

Status: REFUTED by the [regular seven-cycle blow-up family](ramsey_port_pair_counterexample.md). The first displayed member has K=14, a 29-point core with 112 edges and independence 13, and a unique degree-balanced port multiset. Every completion has an independent 16-set. Yet D=0 and an exact degree-balanced dual prevents every stated certificate, even with unrestricted nonnegative maximum-set weights. The original conjecture is retained below as the tested claim. This is not ROOT-MIX-07 with another filter added. It asks for a strict certificate rather than exact equality of a particular fractional capacity. Parent clues: the prior incidence-moment alternative and six-port certificates, CAT-GATE, and the source-review packet. No efficiency or historical priority claim is made.

## Declared source domain

Fix K≥3. Let H be a named triangle-free predecessor core with α(H)=K−1, order h, and

    e(H)=K(h−K+1)/2.

Let F be ALL independent (K−1)-sets of H. The proposed regular assembly adds a root and K independent arms, each contacting some T∈F. Repeated choices are allowed. A full legal assembly must obey

    Σ_j 1[x∈T_j]=K−deg_H(x)

at every core point, and must have independence at most K. This degree-cover equation and the displayed edge count are forced by K-regularity of the assembled graph. The conjecture concerns this declared regular interface, not all irregular Ramsey candidates.

## Explanatory claim

Every failure of legal assembly at such an interface is detectable by a signed PAIR-additive incidence potential together with exact degree-cover balance. Higher-order independent-set obligations do not create an additional undetectable obstruction in this source domain.

Precisely, exactly one of the following exists:

1. An actual K-tuple of port neighborhoods giving a legal K-regular rooted graph.
2. A certificate of the following fixed form.

Choose signed rational coefficients c_uv on independent core pairs and signed rational coefficients a_x on core points. For every I∈F define

    z_I=Σ_({u,v}⊆I) c_uv,

and require z_I≥0. For T∈F put

    w(T)=Σ_(I∩T=∅) z_I + Σ_(x∈T) a_x.

The strict certificate condition is

    K min_(T∈F) w(T) > Σ_(I∈F) z_I + Σ_x a_x (K−deg_H(x)).

The coefficients may depend on the complete named core. They are not required to be functions of degrees, codegrees, or a small histogram; prior research already refutes that coarse restriction in a relevant finite class. Pair order is the order of the coefficient expansion over independent sets, not permission to omit larger independent-set constraints from legality.

## Why a certificate excludes an actual assembly

Each independent (K−1)-set I can be disjoint from at most one installed port neighborhood, or I and two arms would form an independent (K+1)-set. Summing w(T_j) over the K actual ports and using z≥0 and the exact degree-cover equation gives

    K min_T w(T) ≤ Σ_j w(T_j)
      ≤ Σ_I z_I + Σ_x a_x (K−deg_H(x)),

contradicting the strict certificate. Signed a_x are legitimate because the degree-cover constraint is an equality. Thus certificate soundness is proved. Completeness was the open part; the linked counterexample now refutes it.

## Decisive tests

A refutation must supply an eligible H, a proof that it has no legal regular assembly, and a proof that no certificate of the stated form exists. A dual certificate for the corresponding linear system is suitable for the last item. Failed coefficient search alone is not.

A particularly strong obstruction to the certificate is a nonnegative rational port distribution y_T satisfying

    Σ_T y_T=K,
    Σ_(T containing x) y_T=K−deg_H(x),
    Σ_(T disjoint I) y_T≤1 for every I∈F.

These relations prevent even unrestricted nonnegative z from yielding the displayed contradiction. If the same H has no actual legal assembly, this is a decisive counterexample. It could expose an integrality obstruction or an independent-group condition beyond the maximum-set tests. The source and all constraints must be fixed before the test.

A proof must derive completeness from the declared predecessor conditions uniformly, rather than infer it from a list of successful instances. The known 39-residual six-port calculation is a positive control: its certificates already fit the formula with a_x=0. Its catalogue-dependent verification is not a proof of this general conjecture. The recorded 34-edge controls illustrate non-exclusion in their own scope; they are not silently treated as satisfying the present regular edge-count hypothesis.

## Prior-research follow-up

[Source review and exact degree-balanced moment alternative](ramsey_port_pair_prior_research_clues.md). The old separation theorem extends to the signed degree prices: absence of the stated certificate is equivalent to a nonnegative probability vector λ and slack η with K Vλ=b and P^T(KDλ+η)=P^T 1. This is an exact dual description, not a proof of completion. Prior sources identify smaller maximal independent sets and fractional-to-integer gaps as separate risks. A common unrestricted integer certificate-generation recurrence already exists for the 39-residual control family; a classification-free proof and pair-additive output are not established by that recurrence.

## Acceptance boundary

If a counterexample exists, PORT-PAIR-01 is false. Adding triple coefficients, extra constraints, or an additional source predicate produces a new conjecture. If it is proved, the result supplies a strict rational exclusion mechanism for the regular branch, not an automatic threshold theorem for irregular branches or an efficient coefficient generator.

Source pointers: `research/chatgpt/ramsey/ramsey_incidence_moment_duality_2026-11-09.md`, `research/chatgpt/ramsey/ramsey_r37_complete_six_port_obstruction_2026-11-09.md`, and `research/grothendieck/ramsey_root_mixture_prior_research_clues.md`.
