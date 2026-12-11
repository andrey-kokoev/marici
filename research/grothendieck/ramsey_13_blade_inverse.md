# Inverting the five-label blade test at order 13

For any simple symmetric triangle-free relation on 13 labels with independence number at most four, retain every five-label set whose internal degrees all equal two. Retain no internal ordering. Two labels are related **if and only if they occur together in ten retained sets**. The only other pair counts are four and six. No uniqueness theorem, cyclic embedding, or catalogue is needed.

## Derive the rooted incidence counts

Every degree is four: the neighbors are independent, and the nonneighbors have independence number at most three and hence number at most eight by R(3,4)=9. At an arbitrary root v write A=N(v). For a nonneighbor x let c(x)=|A∩N(x)|. This is positive since A cannot take x. The 3+c(x) labels outside the closed neighborhoods of v and x cannot contain an independent triple; otherwise v,x would complete a five-set. R(3,3)=6 implies c(x)≤2. There are eight nonneighbors with twelve contacts into A, hence four singleton supports and four doubletons.

The singletons are distinct: two copies share a neighbor, are nonadjacent, and with the three untouched labels in A would make an independent five-set. The doubletons are distinct: a repeated pair of labels in A already shares v and would then have at least three common neighbors. Each label of A occurs three times outside v, once in a singleton and twice in a doubleton. Thus the doubleton pairs form a simple four-cycle on A.

Write p_i for the singleton on label i and q_ij for a doubleton. Each doubleton ij forces p_i and p_j adjacent: otherwise p_i,p_j,q_ij and the two unused labels of A are independent. Thus the four p's contain a four-cycle, with no diagonals by triangle exclusion. Each p has exactly one remaining neighbor, a doubleton. These four edges use four of the eight available outside incidences at the q's. The remaining four incidences give two q–q edges. Only complementary label pairs can be joined; there are exactly two such candidate edges and they are disjoint. Thus each q has one singleton and one doubleton neighbor outside A. No choice of the p–q matching is needed.

## Count pair incidences by composing contacts

Let M be the zero-one adjacency matrix. (M²)_vx counts common neighbors for x≠v. On A it is zero, on singletons one, on doubletons two. For singleton p its neighbors have types A,p,p,q, so (M³)_vp=0+1+1+2=4. For doubleton q its neighbors have types A,A,p,q, so (M³)_vq=0+0+1+2=3. For a contact a in A, its neighbors are v,p,q,q. Thus (M⁴)_va=0+4+3+3=10, since (M³)_vv=0.

Every closed five-step walk is a simple five-cycle here: a repetition apart from closing splits the walk and would give an odd closed walk of length at most three. A chord would also give a triangle. For an edge va, each four-step walk v→a closes along av and counts its blade once. For a nonedge vx each blade has a unique two-step arc and complementary three-step arc from v to x. Conversely any such pair closes to a five-cycle. Hence its multiplicity is (M²)_vx(M³)_vx, equal to 1·4=4 for p and 2·3=6 for q.

With the root arbitrary this proves the inverse formula on the entire layer. There are four labels of each type relative to each root. Summing the pair counts at a root gives 4(10+4+6)=80, or 20 blades at that root since each contains four other labels. Summing over all roots gives 13·20/5=52 blades. Both counts are consequences, not input parameters.
