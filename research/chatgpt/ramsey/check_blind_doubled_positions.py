"""Test only the existing doubled-position protection policy. Detect charts
on the old vertices BEFORE adding the withheld row; preserve original names."""
from check_six_spoke_row_origins import h
from check_nested_seed_copy import blue_pair_templates
for new,other,W in [(21,2,list(range(n))) for n in range(16,22)]+[(2,21,sorted(set(range(22))-{2}))]:
    assert new not in W and other in W;old=[{j for j,v in enumerate(W) if v in h[u]} for u in W]; charts=blue_pair_templates(old); print('old size',len(W),'withheld',new,'charts',len(charts));
    for first in [False,True]:
        R=(h[new]-{other})|({other} if first else set());bad=[]
        for anchors,(_,pair) in charts.items():
            A={W[i] for i in anchors};P={W[i] for i in pair}
            if not R&A and R&P and P-R:bad.append((sorted(A),sorted(P)))
        print('first',first,'violations',bad)
