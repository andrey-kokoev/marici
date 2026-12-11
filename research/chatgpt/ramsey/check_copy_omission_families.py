"""Before using the catalogue, vary both exterior footprints. Omit one copied
first contact, or none. Count forced first links and catalogue fits separately."""
from check_both_mate_maxima import run,initial_pair,two_arm_step,pivot,K,product,wire_footprints
from collections import Counter
from pathlib import Path
import subprocess,sys,csv
p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));V=set(range(14));g=[{j for j in V if j!=i and m[tuple(sorted((i,j)))]} for i in range(14)];p=pivot(g);N=g[p];H=V-N-{p};orig=[{i for i in V if m[i,j]} for j in (14,15,16)];mask=lambda S:sum(1<<i for i in S)
cs=[(set(q),b) for n,b in [(3,True),(4,False)] for q in K(sorted(V),n) if all(m[e]==b for e in K(q,2))];data=[];keys=[];stats=Counter()
for omit in [None]+[(j,i) for j in (15,16) for i in sorted(orig[j-14]&N)]:
    choices=[]
    for j in (15,16):
        fixed=orig[j-14]-H
        if omit and omit[0]==j:fixed=fixed-{omit[1]}
        rows=[fixed|set(q) for k in range(7) for q in K(sorted(H),k)];choices.append([r for r in rows if all((not s<=r if b else bool(s&r)) for s,b in cs)])
    for a,b in product(*choices):
        try:h,tr=wire_footprints(g,[orig[0],a,b],(4,5))
        except ValueError:stats[omit,'reject']+=1;continue
        kind=('forced' if (15,16) in tr.forced else 'copy' if (15,16) in tr.copies else 'default')+str(int(16 in h[15]));data.append((omit,sorted(a&H),sorted(b&H),kind));prefix=[mask(s&set(range(15))) for s in h[:15]];keys.append([mask(s&set(range(15))) for s in h[15:]]+[int(16 in h[15])])
assert len(set(map(tuple,keys)))==len(keys);path=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6';res=subprocess.run([sys.argv[1],str(path)],input=' '.join(map(str,prefix+sum(keys,[]))),text=True,capture_output=True,check=True);counts=list(map(int,res.stdout.split()));assert len(counts)==len(data)
for (omit,a,b,k),n in zip(data,counts):
    stats[omit,'legal']+=1;stats[omit,k]+=1
    if n:stats[omit,'fits']+=1;print('FIT',omit,a,b,k,n)
for omit in dict.fromkeys(x[0] for x in data):print('totals',omit,{k:n for (o,k),n in stats.items() if o==omit})
