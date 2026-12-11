# Why the nested tests alone cannot give the three-stay induction

For every d≥5 (n=d+3), the square unmodified nested template matrix is singular over Q. This is an all-orders identity, not a rank extrapolation. It is a relation between **test graphs modulo isolate padding**, not a new relation between reachable histories.

Index the nested graph by (b,c) as in [the induction certificate](ramsey_three_stay_strip.md). Write N(i,j) for its critical row at b=d−i, c=d−j. Set s=d−3. The following table gives the coefficients of an identically zero linear combination; omitted cells have coefficient zero.

| (i,j) | coefficient |
|---|---:|
| (3,4) | −2s |
| (3,3) | 2s−2 |
| (2,4) | 3s |
| (2,3) | −3s+4 |
| (1,4) | −s |
| (1,3) | −s−4 |
| (1,2) | 4s |
| (1,1) | −2s+2 |
| (0,3) | s+2 |
| (0,2) | −2s−2 |
| (0,1) | s |

In particular the row (b,c)=(d,d−1), previously removed on finite rank evidence, is provably redundant at every such d.

## From the critical matrix to a polynomial identity

Give the vertices independent uniform times in [0,1]. Use three cuts x≤y≤z. The joint survival polynomial F is the probability that cover sizes at the three cuts are at most 0,1,2 respectively. The top homogeneous part uses bin weights a=x, b=y−x, c=z−y, and −(a+b+c) for the outside bin (instead of 1−z).

If a combination of graphs at the same order has zero top survival part, it has zero critical row. To see this, take the negative mixed third derivative to obtain the joint density of stay times. For a history with runs of I of lengths r0,r1,r2,r3, its order count contributes the monomial ∏ gap_i^ri/ri!, with gaps x,y−x,z−y,1−z. Consequently the homogeneous density in four formal gap variables, for that combination, vanishes after putting the fourth gap equal to minus the sum of the first three. It is divisible by the sum of all four gaps. In divided-power monomials multiplication by that sum is exactly shuffle insertion of one I (coefficient r_i+1 for insertion in gap i). The resulting order vector pairs to zero with every Θ word test because its word derivative ∂_I Θ is zero. This argument requires no assumption about ranks or the choice of basis.

## A finite polynomial proof for infinitely many orders

Write d=k+4. In each table row mark the three centers and four outside vertices of masks 1 (i copies), 3 (j−i copies), 7 (4−j copies). The k remaining vertices have mask 7. Form the exponential generating series in k for the top survival polynomial using variable t. For each of the 4^7 assignments of marked vertices to bins, compute the largest allowed count of extra vertices at each cut. For a prefix with center set C, marked outside masks M, and h extra vertices, its minimum cover size is

min over U⊆C of |C−U| + #{m∈M: m meets U} + h [U nonempty].

Thus each cap is −1 (impossible), 0, 1, 2, or unbounded. A cut that passes at h=3 is unbounded: only U empty can give cover size ≤2. Discard impossible assignments. Let L be the last finite cap, or 0 if none. Enumerate at most two extra vertices in the first L bins, rejecting earlier cap failures. The remaining bins are free and give exp(−t times the sum of the first L bin weights). It follows that each series is a sum over L=0,1,2,3 of exp(−t prefix_L) times a polynomial of t-degree at most two.

For each coefficient A(k+1)+B in the table, apply A(t d/dt+1)+B to the corresponding series. The [integer polynomial checker](ramsey_three_stay_nested_identity.py) expands the four coefficients of the formal exponentials and verifies **every monomial is zero**. This proves the identity simultaneously in k, rather than sampling orders. It uses 11 templates, no inverse matrix, and no graph catalogue.

## Limit

The row relation proves the critical matrix has corank **at least** one. The earlier nonsingular replacement certificates imply exact corank one through n=14 where this identity applies. They do not establish that bound at every order. The next proof needs a lower bound for the retained nested rows and a test for the replacement graph modulo their span. A row relation alone cannot prove that the new graph is outside the span.
