"""Direct check of two [5,5] extensions. Rows are certificates, not a selector."""
from itertools import combinations
from ramsey_forward_constructor import initial_pair, two_arm_step
from check_square_source_growth import run

ROWS = {
    (3,5): [(0,2,3,5,6,7,9,13,14,16,20), (0,5,6,7,11,15,17,18,19,22),
            (1,7,9,10,11,12,14,16,18,20,22,23), (1,2,4,5,8,11,13,14,15,16,18,19,20,21,23)],
    (4,4): [(0,1,3,5,13,15,16,17,18,19,21,22), (0,1,4,8,10,11,12,14,16,18,20,23),
            (2,3,4,6,8,9,12,13,15,18,22,23), (4,5,6,7,9,10,11,12,14,15,16,17,19,20,21)]}

if __name__ == '__main__':
    p,_ = two_arm_step(initial_pair())
    for via,rows in ROWS.items():
        _,m,_ = run(p,(0,1),via)
        for j in range(24,31):
            for i in range(j):
                m[i,j] = i<24 if j<27 else (i>=27 or i in rows[j-27])
        assert all(len({m[e] for e in combinations(q,2)})==2 for q in combinations(range(31),5))
        print(via,'verified order 31')
