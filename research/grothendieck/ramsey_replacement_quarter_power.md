# Cost two when the first independent-set count is a power of two

Let rho(G)=i(G)/2^|V(G)|, including the empty independent set. To realize a=2^k on k+2 vertices requires density 1/4. To obtain *minimum* cost two, exclude b attainable at cost zero or one. Those lower costs have odd parts 1, 3, 5, respectively (the one-extra core is a four-vertex path). For k>=3 these lower-cost lists contain every b<=2^k with those odd parts. There are no quarter-density cores at all at orders below 6.

## Why the computation is exhaustive

**Gap below one half.** Every triangle-free H with density below 1/2 has density at most 15/32. To see this, choose a maximum-degree vertex v of degree D. Splitting on v gives 2 rho(H) = rho(H-v) + 2^(-D) rho(H-N[v]). If H-v has no edge, the density exceeds one half. If D>=3 and H-v has an edge, the right hand side is at most 3/4+1/8. If D=2 and H-v has at least two edges, its density is at most 5/8 (two adjacent edges give 5/8; disjoint edges give 9/16). If D=2 and H-v has one edge, the non-isolated vertices form either a four-vertex path (density 1/2) or a three-vertex path and a disjoint edge (15/32). For D<=1 the density is (3/4)^t for t disjoint edges, which is below 1/2 only for t>=3.

Thus for a quarter-density G, rho(G-v)<1/2, and 1/2 <= 15/32 + 2^(-D). In particular D<=5.

**Components.** Their independent-set counts multiply to a power of two, so every component count is a power of two. Every nontrivial connected component therefore has density 2^(-t) for a positive integer t. Removing isolated vertices leaves either one connected quarter-density graph or two connected half-density graphs, necessarily two four-vertex paths (also follows from the gap proof's equality cases).

**Connected case.** Every spanning tree has maximum degree <=5 and density >=1/4. Deleting a leaf cannot lower density: a uniform random subset of the smaller tree must already be independent for the larger subset to be independent. Grow trees from one vertex by adding leaves, and keep only trees satisfying these two necessary conditions. The sorted rooted-parenthesis representation, minimized over all root choices, identifies trees up to isomorphism. Counts at orders 1 through 11 are 1,1,1,2,3,6,10,12,6,2,1; the next level is empty. From each tree add missing edges in increasing index order. Stop on a triangle, a degree violation, or density below one quarter. Report equality and stop that branch, since a new edge strictly lowers the count. This exhausts all connected quarter-density graphs, with harmless repeated representations. Connected matches have orders 6,7,8,9 only.

**Deletion counts.** Enumerate the independent deletions on each matched core. In the two-path case take all products of two entries from {3,4,5,6,8}. A core of order n with deletion count q*2^e, q odd, can contribute q*2^j after adding k+2-n isolates exactly when j>=e and k-j>=n-2-e. These two inequalities account both for available isolates and for the ability to delete any number of them. Discard odd parts 1,3,5 and remove redundant pairs of lower bounds. Run `python ramsey_replacement_quarter_power.py` to reproduce the following table. Each option (e,d) means j>=e AND k-j>=d; options in the same row are alternatives.

| Odd q | (e,d) |
|---|---|
|7|(0,4) or (2,3)|
|9,11|(0,4)|
|13|(0,5) or (1,4)|
|15|(0,5) or (2,4)|
|17,19,23|(0,5)|
|21,25|(0,6) or (1,5)|
|27|(1,5)|
|33,37,41|(0,6)|

For k>=6 the eligible exponents for each of the fourteen odd parts form a single nonempty interval (including a singleton). Each interval gains one entry when k increases by one. At k=6 the total is 30, giving 14k-54 thereafter. For k<=3 the total is zero; k=4,5 give 3,13. Compared against full catalogue rows of order k+2, after subtracting lower costs, for each k=1,...,11; all sets matched.
