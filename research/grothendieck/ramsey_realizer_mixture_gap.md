# Mixtures of actual predecessor pieces can hide a capacity gap

Parents: DIAG-CAP-01, LEM-FRONT, CAT-GATE and LEM-PENT. Symbolic construction and complete-family bounds only. No checker, optimizer, or search was run.

## Scope: a complete clone-boundary family

Take three named independent boundary points B={b_1,b_2,b_3}. Require them to have the SAME interior neighborhood C. This is the declared clone-boundary type: it can be obtained by making two false-twin copies of one boundary port. The eligible family contains every triangle-free piece of this type with interior H of allowance at most four and with the stated degree ceiling. It is not restricted to the examples below.

Because the boundary contacts are identical, C is independent. Put J=H−C. The response is

    p(∅)=α(H),    p(S)=α(J) for every nonempty S⊆B,
    d(b_i)=|C|.

This is a typed separator family, not the unrestricted family of all root-arm attachments. It tests a general claim that actual-realizer mixtures are always exact under typed predecessor composition. A claim restricted specifically to unrestricted root-interface families needs a separate test.

## MIX-GAP-01 — The actual capacity is six

Set allowance K=5. The actual partner is one isolated interior point w, with no boundary contacts. It gives the source-derived budgets

    p(∅)≤4,
    p(S)≤4−|S| for nonempty S⊆B,
    d(b_i)≤5.

Since the three nonempty responses are the same, the full-boundary condition requires α(J)≤1. A triangle-free graph of allowance one has at most two vertices. Also |C|≤α(H)≤4. Thus every accepted piece has

    q=|H|=|C|+|J|≤4+2=6.

Attainment is explicit. Take four independent points c_0,…,c_3 and an edge uv. Join c_0,c_1 to u, and c_2,c_3 to v. All boundary points contact exactly c_0,…,c_3. The interior has independence four, the residual J is the edge uv, and the full piece has independence four. Adding w gives independence five and total order 3+6+1=10. All degrees are at most five.

This proves capacity six over the entire declared family, not merely over two displayed candidates.

## MIX-GAP-02 — Two actual pieces give a fractional capacity of at least 13/2

The low piece L has four independent interior points C, all contacted by every boundary point, and no residual J. It has

    q_L=4, p_L(∅)=4, p_L(S)=0 for nonempty S, d_L=4.

The high piece U has the same four independent contact points C plus a five-cycle on 0,…,4. Join c_i to cycle points {i,i+2} modulo five, for i=0,1,2,3. There are no other interior edges apart from the cycle. Every boundary point contacts exactly C.

This is triangle-free. Its interior has independence four: every cycle vertex meets at least one c_i, and every independent cycle pair meets at least two distinct c_i. The only cycle vertices with one contact are 1 and 4, and their contacts are distinct. Any independent cycle group Y therefore joins at most 4−|Y| points of C. The set C attains four.

Thus

    q_U=9, p_U(∅)=4, p_U(S)=2 for nonempty S, d_U=4.

The high piece has maximum degree five: each c_i has three boundary neighbors and two cycle neighbors. Its full-piece independence is five. Both L and U are actual eligible pieces, although U fails after the specified partner w is added.

Their equal mixture has

    average q=13/2,
    average p(∅)=4,
    average p(S)=1 for nonempty S,
    average d=4.

It satisfies every coordinate of the actual remaining budget, but exceeds the proved integral capacity six. This refutes realizer-mixture exactness for this complete typed family. It is not the older construction of a fractional edge assignment without realizing component graphs.

At this first scale, rounding the upper value down still gives six. That limitation is removed by the next product construction.

## MIX-GAP-03 — Two sealed copies give an integer gap

Take two clone-boundary modules with disjoint boundaries of size three and disjoint interiors, and no edges between modules. Each interior still has allowance at most four. Use as actual partner two isolated points w_1,w_2. Set total allowance K=10.

For an actual module let t be the independence number of the full module, including its boundary. Always t≥3. If the two modules and partner are legal, t_1+t_2≤8. The complete-family bounds are

    t=3 implies q≤3;
    t=4 implies q≤6;
    t=5 implies q≤9.

For t=3, the residual J is empty and the contact set has at most three vertices. For t=4, |C|≤4 and α(J)≤1, giving q≤6. For t=5, |C|≤4 and α(J)≤2; the predecessor value M_2=5 gives q≤9. No module can have t≥6 in a legal pair, since the other has t≥3. Therefore every legal pair has total interior order at most twelve. The two six-point attaining modules from MIX-GAP-01 achieve twelve, giving total order 6+12+2=20 and independence ten.

Now mix the actual pair L⊔L with U⊔U in equal proportions. Its average interior order is thirteen, an integer. The average conditional response is additive across modules: a module contributes four when its boundary selection is empty and one otherwise. For any selected boundary set, each module contributes at most four after adding its selected boundary points. Thus all boundary independence inequalities at total allowance ten, including the two isolated partner points, pass. Degree inequalities also pass.

The relaxation therefore admits total order 6+13+2=21, while every actual assembly in the complete declared product family has order at most twenty. The gap survives integer rounding. No claim is made about the unrestricted Ramsey maximum at allowance ten.

## MIX-GAP-04 — The hidden interchange is averaging before a context-dependent maximum

For a piece with boundary B its full independence is

    t(P)=max_S [|S|+p_P(S)].

For L this is four, attained with no boundary points selected. For U it is five, attained with all three boundary points selected. Their mixture satisfies

    max_S [|S|+average p(S)]=4,
    average t(P)=(4+5)/2=9/2.

The mixture concealed the fact that the independent-set witness may depend on the actual chosen piece. In general max of averages is no greater than average of maxima; equality is not guaranteed.

For this example, retaining t(P) as an additional actual-piece observable rejects the mixture immediately. That is a context-sensitive nonlinear summary of the profile before averaging. It is not a proof that one extra scalar suffices for every partner: different partners can select different maximizing boundary coordinates.

## Consequence and residual scope

Actual local realization does not by itself make convex averaging safe. The typed composition programme needs either a proved integrality property for the relevant family, an additional valid constraint, or discrete retention of the coupled choices.

The counterexample uses a complete clone-boundary family and its sealed product. It refutes an unrestricted assertion across such admitted types. It does not establish a mixture gap for the larger family containing all attachment types at an ordinary root interface; a larger family may contain realizers that remove this particular gap. The separate [ROOT-MIX packet](ramsey_unrestricted_root_mixture_counterexample.md) subsequently refutes exact equality for a fully specified unrestricted root candidate domain. That result uses a different example and does not enlarge the scope of the clone-boundary proof.
