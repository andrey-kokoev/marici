"""Pass the compiled catalog_mate_pairs binary as argv[1]. Emit one CSV row per pair."""
import csv,sys,subprocess
from check_both_mate_maxima import initial_pair,two_arm_step,run,pivot,K,product,wire_footprints
from pathlib import Path
DATA=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6'

def mask(s):return sum(1<<i for i in s)
p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));V=set(range(14));g=[{j for j in V if i!=j and m[tuple(sorted((i,j)))]} for i in range(14)];p=pivot(g);H=V-{p}-g[p];orig=[{i for i in V if m[i,j]} for j in (14,15,16)]
choices=[]
for row in orig[1:]:
    ok=[]
    for k in range(len(H)+1):
        for q in K(sorted(H),k):
            r=(row-H)|set(q)
            if not any(all(m[e]==b for e in K(c,2)) for n,b,S in [(3,True,r),(4,False,V-r)] for c in K(sorted(S),n)):ok.append(r)
    choices.append(ok)
assert list(map(len,choices))==[12,12];status={};keys=[]
for i,(a,b) in enumerate(product(*choices)):
    try:h,_=wire_footprints(g,[orig[0],a,b],(4,5))
    except ValueError as e:status[i]=str(e);continue
    prefix=[mask(r&set(range(15))) for r in h[:15]];keys.append((i,[mask(r&set(range(15))) for r in h[15:]]+[int(16 in h[15])]))
args=prefix+[z for _,key in keys for z in key];res=subprocess.run([sys.argv[1],str(DATA)],input=' '.join(map(str,args)),text=True,capture_output=True,check=True);counts=list(map(int,res.stdout.split()));assert len(counts)==len(keys)
for (i,_),n in zip(keys,counts):status[i]=n
w=csv.writer(sys.stdout,lineterminator='\n');w.writerow(['mate15_exterior','mate16_exterior','hosts_or_writer_error']);
for i,(a,b) in enumerate(product(*choices)):w.writerow([' '.join(map(str,sorted(a&H))),' '.join(map(str,sorted(b&H))),status[i]])
