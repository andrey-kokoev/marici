"""Build a Markdown table of labeled survivor counts and their disjoint layers.
Run with uv run --with sympy python ramsey_factorized_core.py. Positive entries
for k=6 use the catalogue orbit sums; k=7 uses the direct prefix and catalogue
orbit sums at 21/22. None means uncomputed, not zero."""
import json
from pathlib import Path
from sympy import factorint
from itertools import combinations
D=Path(__file__).parent
A={3:[1,1,2,6,18,12],6:[1,1,2,7,41,388,5788,133080,4569085,220280031,13387721085,855547682274,46066077207144,1559818561495320,21898146437798400,82000587092054400,47275926432134400,1289366926848000],7:[1,1,2,7,41,388,5789,133500,4681281,245743539,18906554520,2050779751602,293079039138522,49542754664297910,8637348406461891762]+[None]*6+[56848389629244457660416000,183291309588116201472000]}
for k,rows in json.loads((D/'ramsey_layer0_survivor_compare.json').read_text()).items(): A[int(k)]=[r['count'] for r in rows]
def val(n,k):return A[k][n] if n<len(A[k]) else 0
def fmt(x):
 if x is None:return '—'
 if x<=1:return str(x)
 return '·'.join(str(p)+(str(e).translate(str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')) if e>1 else '') for p,e in sorted(factorint(x).items()))
def table(title,headers,rows):return [title,'','| '+' | '.join(headers)+' |','|'+'---:|'*len(headers)]+['| '+' | '.join(row)+' |' for row in rows]+['']
report=['# Labeled Ramsey cores by column and case','','A dash means uncomputed. All counts refer to fixed labels.','']
for split in [False,True]:
 rows=[]
 for n in range(1,24):
  v=[val(n,k) for k in range(3,8)];w=[v[0]]+[None if b is None or a is None else b-a for a,b in zip(v,v[1:])];rows.append([str(n)]+list(map(fmt,w if split else v)))
 report+=table('## '+('Disjoint cases: largest all-negative set size' if split else 'Cumulative counts: the shared core for k → k+1'),['Labels']+(['≤2','3','4','5','6'] if split else [f'(3,{k})' for k in range(3,8)]),rows)
# Independently classify a row by both its parent and its child at 6 -> 7 labels.
n=6; pairs=list(combinations(range(n),2)); counts={k:[0,0,0] for k in range(3,7)}
for mask in range(1<<len(pairs)):
 adj=[0]*n
 for i,(a,b) in enumerate(pairs):
  if mask>>i&1:adj[a]|=1<<b;adj[b]|=1<<a
 if any(adj[a]>>b&1 and adj[a]&adj[b] for a,b in pairs):continue
 ind=[0]
 for i in range(n):ind += [s|1<<i for s in ind if not s&adj[i]]
 alpha=max(s.bit_count() for s in ind);maxsets=[s for s in ind if s.bit_count()==alpha]
 for row in ind:
  child=alpha+int(any(not row&s for s in maxsets))
  for k,c in counts.items():
   if child<k:c[0]+=1
   elif child==k:c[1 if alpha<k else 2]+=1
rows=[]
for k,c in counts.items():
 assert c[0]==val(7,k) and sum(c)==val(7,k+1);rows.append([str(k)]+[fmt(x) for x in c])
report+=table('## Six to seven labels: shared and new children, by parent',['k → k+1 (starting k)','Shared children','New from shared parents','New from loose-only parents'],rows)
(D/'ramsey_factorized_core.md').write_text('\n'.join(report)+'\n',encoding='utf-8')
print(counts)
