# Saturated independent set obstructs extension

**Lemma.** Let G be a finite triangle-free graph with independence number at most a, where a≥1. If G has an independent set I of size a and every vertex of I has degree a in G, then no induced extension of G by one vertex is triangle-free with independence number at most a.

**Proof.** Write x for the new vertex. If x misses I, then I together with x is an independent (a+1)-set. Otherwise x joins u in I. The degree of u is now at least a+1. Its neighbors must be independent in a triangle-free extension, again a contradiction. ∎

**Local corollary.** It suffices to find a vertex v of degree a all of whose neighbors also have degree a. Take I=N(v). This form needs only degrees and one neighborhood; it does not require a list of maximum independent sets. Nonexistence of a one-vertex extension also rules out larger induced extensions, by restriction. Absence of a saturated neighborhood is not an extension certificate.

**Instance.** At a=6, in the fixed [21-vertex parent](ramsey_21_saturated_star.py), vertex 0 has neighborhood {4,7,10,11,14,18}. All six have degree six. The lemma excludes an extension of this parent, not all graphs on 22 vertices.

**Simultaneous coverage bound (a≥2).** Partition the vertices into T of degree a and D of degree below a. The support S of a legal new vertex must be independent and contained in D. For each v in T it must hit the independent a-set N(v), so T is contained in the union of the neighborhoods of S. Hence |T|≤Σ_{u in S}|N(u)∩T|≤(a−1)|S|. In particular, if D contains m vertex-disjoint edges, extension requires |T|≤(a−1) min(a, |D|−m): S takes at most one endpoint of each such edge. This test needs any exhibited matching, not a maximum matching. For the 21-vertex parent, |T|=17 and D={12,16,17,20}. Edge 12–17 alone gives |S|≤3 and thus capacity at most 15, less than 17. This second proof does not need the six neighbors of vertex 0 or a list of maximum sets.

This is an elementary sufficient obstruction, not a claim of novelty. Its proof is independent of any computation minimizing hit tests.
