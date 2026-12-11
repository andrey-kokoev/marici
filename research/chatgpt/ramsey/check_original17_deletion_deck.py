"""Which 16-vertex deletions of the unmodified 17 are seen from a known 42?"""
from check_cross_route_return import initial_pair,two_arm_step,run
from pathlib import Path
import subprocess,sys
from collections import Counter
p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));path=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6'
for v in range(17):
    W=[i for i in range(17) if i!=v];r=[sum(1<<j for j,b in enumerate(W) if a!=b and m[tuple(sorted((a,b)))]) for a in W];res=subprocess.run([sys.argv[1],str(path)],input=' '.join(map(str,r)),text=True,capture_output=True,check=True);cnt=Counter(int(l.split()[0]) for l in res.stdout.splitlines());print(v,len(cnt),sum(cnt.values()),flush=True)
