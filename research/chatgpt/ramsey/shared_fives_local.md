# What actually forces the two named fives?

In `check_double_cap_neutrals.py` the row with failures {6,17,19,20,23} and {13,17,19,20,23} has **both** 7--y and 12--y missing. Its single-miss control ends at 23 vertices and makes no such claim. Use first for a hit, second for a miss, y=14 and p=13.

On the recorded double-miss traces, the six pairs in the common four {17,19,20,23} have the following shared first edges. Each pair must miss, or the shared edge completes a first four. No other tail row is used in this deduction.

| pair | shared old first edge |
|---|---|
| 17,19 | 7--10 |
| 17,20 | 5--7 |
| 17,23 | 2--10 |
| 19,20 | 2--4 |
| 19,23 | 8--9 |
| 20,23 | 8--11 |

The recorded traces miss 6 and p on all four vertices. In particular 6 and 17 cannot meet because both hit 5--y. Only the last two blocking edges in the table are square edges.

**If y hits 12**, keep the two named y-hits 15,16 from the square argument: both miss 5,8; 15 meets 9, 16 meets 11, and 15 meets 16. Before assigning row 17 there is an exact local constraint: **every further vertex must meet 5 or 12**. Here are the deductions. Each row lists the one forced link and the clique that would fail with the opposite sign.

| link | forced sign | test |
|---|---|---|
| 3--16 | miss | 3,11,y,16 |
| 4--15 | miss | 4,9,y,15 |
| 11--15 | miss | 11,y,15,16 |
| 4--16 | hit | 3,4,5,8,16 |
| 12--16 | miss | 4,12,y,16 |
| 10--16 | hit | 3,5,10,12,16 |
| 10--15 | miss | 10,y,15,16 |
| 6--15 | hit | 4,6,10,11,15 |
| 12--15 | miss | 6,12,y,15 |

Thus 0,1,2,3,10,p,15,16 all miss both 5 and 12. Since 5 and 12 miss one another, the common misses contain no second triple; as in the whole graph, they contain no first four. Nine such vertices are impossible: each could have at most three second neighbors (they form a first clique) and at most five first neighbors (six give a monochrome triangle by R(3,3)=6). On nine vertices all first degrees would then be five, with odd sum. This proves the constraint. The recorded 19 misses both 5 and 12, so the original contacts cannot be kept in this branch.

**Keeping the square instead of the whole traces.** The following changes to the recorded double-miss matrix give a legal prefix on 0..22 and a trial at 23. Make 12--y, 12--19, 4--23 and 17--23 hits. Make 12--16, 10--23, 18--23 and 22--23 misses. Leave every other link unchanged. All contacts with the square, all later contacts with p,y, and all three mutual links of 19,20,23 stay fixed. Vertex 19 now hits 12 as required. Vertex 23 no longer hits 10, so the old edge 2--10 no longer blocks 17--23. Their hit breaks both named fives. The trial passes every first-four test and every test with at most two vertices from 18..23. It fails nine other second-five tests: this is not a legal 24.

Run `python -B check_shared_fives_local.py` in this directory. The implication uses only 0..16; the full matrix is used to check the counterexample, not as a hypothesis for the implication.
