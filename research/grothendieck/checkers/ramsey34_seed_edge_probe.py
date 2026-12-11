"""Compare the projected seed-edge patterns of two live eight-header branches."""
from itertools import product
from ramsey34_signed_latin_branches import solve

# Of ten seed edges, six are fixed by the seed and reversal; 13 is blue
# in both branches. Only 04,14,34 have unspecified colors.
free=((0,4),(1,4),(3,4))
for branch in (3,5):
    patterns=[]
    for flags in product((False,True),repeat=len(free)):
        requests=[(*pair,f) for pair,f in zip(free,flags)]
        # Fixing a fresh negative at 5 leaves 6,7 exchangeable; for reuse
        # all of 5,6,7 are exchangeable. Enumerate the positive counts.
        extras=list(range(6 if branch==5 else 5,8))
        for k in range(len(extras)+1):
            plus={0,2,*extras[:k]};t=solve(8,plus,branch,requests)
            if t:
                assert all((t[i][j] in plus)==red for i,j,red in requests)
                patterns.append(''.join('R' if f else 'B' for f in flags));break
    print('reuse' if branch==3 else 'fresh',patterns,flush=True)
    probe=[(4,4,3)]  # T(-w3,-w3) = -w2; does not query the branching cell
    feasible=any(solve(8,{0,2,*extras[:k]},branch,cell_requests=probe) for k in range(len(extras)+1))
    assert feasible==(branch==5)
    print('named diagonal probe:',feasible)
