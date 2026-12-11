"""Supply the order-18 and order-19 catalogue row enumerators as argv[1:3]."""
from check_recognized_rim_rows import V,h,ok,m,mask,combinations,sys,Path,subprocess
from itertools import combinations_with_replacement
labels={r:k for r,k in zip(sorted(ok),'ABCDE')};assert len(labels)==5
adj=set()
for r in sorted(ok):
    G=[s.copy() for s in h]+[{i for i in V if r>>i&1}]
    for v in G[-1]:G[v].add(18)
    res=subprocess.run([sys.argv[2],str(Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6')],input=' '.join(str(mask(s)) for s in G),text=True,capture_output=True,check=True)
    c=[(mask(q),b) for k,b in [(3,True),(4,False)] for q in combinations(range(19),k) if all((j in G[i])==b for i,j in combinations(q,2))]
    delta=(r&mask(m.meet|m.miss))^mask(m.meet)
    print(labels[r],'fixed changes',[i for i in sorted(V) if delta>>i&1])
    for s in map(int,res.stdout.split()):
        if all((s&t!=t if b else s&t!=0) for t,b in c):
            j=labels[s%2**18];adj.add((labels[r],j));print(' next',j,'mutual',s>>18)
assert all((b,a) in adj for a,b in adj);assert adj and not any(all(e in adj for e in combinations(q,2)) for q in combinations_with_replacement(labels.values(),3))
print('maximum induced [4,5] catalogue extension of this 18: 20')
