# Order 23: sparse graph of opposite pairs, without a core catalogue

This addresses only the outstanding **six-regular case**. Assume G is simple, triangle-free, six-regular on 23 vertices, with independence number at most six. Put c(u,v)=|N(u)∩N(v)|. The argument below is symbolic. It does not import a catalogue, fractional certificate, or the value of R(3,7).

## Codegrees and parity

A nonedge uv has c≥1: otherwise N(u) plus v is an independent seven-set. The nonneighbors of both u and v, excluding u,v, form a graph J of order 9+c and independence number at most four. A triangle-free graph of independence number at most three has at most eight vertices (at nine the maximum degree is three, while R(3,3)=6 gives minimum degree three; the degree sum cannot be odd). Thus in J each vertex has at most eight nonneighbors and degree at most four, so |J|≤13. This gives c≤4. In case c=4, J is four-regular on 13 vertices, with 26 edges. H=G−N[u] has 16 vertices and 33 edges. The vertex v has only two neighbors x,y in H. Neither can touch the four common neighbors of u,v, so each has degree at least four in H. They are nonadjacent. Thus e(H)=e(J)+deg_H(x)+deg_H(y)≥34, impossible. Hence c is 1, 2 or 3.

At each root, if h nonedges have codegree three, the counts at codegrees one, two and three are 2+h,14−2h,h: there are 16 nonneighbors and exactly 30 two-edge paths. The number of squares through the root is consequently 14+h. If f is the total number of unordered pairs of codegree three, counting squares by their four vertices gives 4 C₄=322+2f. Hence f is odd.

## A constraint inside each forced copy of K₂,₃

There is no K₃,₃. If there were, each of its six vertices would have three neighbors outside it. Two vertices in the same part already have three common neighbors, so cannot share any outside neighbor. Two vertices in different parts are adjacent, so cannot share one either. This would need 18 distinct outside vertices; only 17 are available.

Take a codegree-three pair P={u,v} and its three common neighbors C={a,b,c}. Each of the three pairs in C has codegree two or three. Write t for the number with codegree three. The common neighborhood of all three vertices of C is exactly P by K₃,₃ exclusion. Thus inclusion–exclusion gives |N(a)∪N(b)∪N(c)|=18−(6+t)+2=14−t. The vertices outside both C and this union number 6+t. They have independence number at most three because they can take all of C. The eight-vertex bound gives **t≤2**. In particular some pair in C has *exactly* P as its common neighborhood. If t=2 the vertices avoiding C form a triangle-free graph on exactly eight vertices with independence number at most three.

## Global consequence

Define M on the f unordered pairs of codegree three. Join distinct P,Q when they are opposite pairs of a square in G (all four cross edges). The degree of P in M is exactly t. Consequently **M is a disjoint union of paths, cycles and isolated vertices, and its order is odd**. This is a constraint across all roots simultaneously, not a test on a stored 16-vertex core.

Any odd cycle in M has length at least eleven. A triangle in M would give a triangle in G, using one vertex from each node. On a cycle of length k≥5 write P_i for its nodes. The distinct pairs P_i,P_{i+2} lie in the three-element common neighborhood of P_{i+1}, so share one vertex x_i. Then x_i is adjacent to x_{i+1} and x_{i+3}: use the cross edges between P_i and P_{i+1}, and between P_{i+2} and P_{i+3}, respectively. These assertions are valid with cyclic indices and do not require all the x_i to be distinct. For k=5,7,9 there is a closed three-step walk of respective increments (1,1,3), (1,3,3), (3,3,3). Its image in a loopless G is a triangle. This excludes all three lengths.

Thus at least one component is a path of odd order (including an isolated pair), or an odd cycle of length ≥11. This **is not a contradiction**. To finish by this route one must exclude those alternatives, not merely prove that some K₂,₃ exists. No claim of an enumeration-free upper bound follows yet.
