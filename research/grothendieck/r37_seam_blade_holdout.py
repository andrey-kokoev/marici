from itertools import combinations,permutations
from types import FunctionType
from hashlib import sha256
from pathlib import Path
from r37_seam_blade_decider import predict,capacities,S,P
from ga_frame_trial import graph,grow,check
from collections import Counter
assert sha256(Path(__file__).with_name('r37_seam_blade_decider.py').read_bytes()).hexdigest()=='8d9ed4160c22783756c6339d663b037281c6289a49246d4cd6e71a2e4eb05774'
C=capacities();one=[(i,) for i in range(5)];panel=[(g,m) for g in range(1,9) for m in one+P]
def reader(rows):
 f=FunctionType(predict.__code__,{**predict.__globals__,'S':rows,'P':P+one});return lambda c,g,m:not (lambda v:v[0] or v[1]>=7)(f(c,g,m,C))
def direct(rows,c,g,m):
 a=graph(10,[(*r,g) if i in m else r for i,r in enumerate(grow(rows,g))],c);return bool(check(a,32767,3,7))
def canon(rows):return min(sorted(rows),sorted(tuple(8-x for x in reversed(r)) for r in rows))
def run():
 seen=set();matched=0;matched_predictions={}
 for i in range(5):
  for r in combinations(range(9),3):
    if min(r[1]-r[0],r[2]-r[1])<2:continue
    rows=tuple(r if k==i else s for k,s in enumerate(S));key=tuple(canon(rows))
    if key in seen or key==tuple(canon(S)):continue
    seen.add(key);read=reader(rows);rep=[[],[]]
    def legal(c):return bool(check(graph(9,rows,c),16383,3,7))
    opts=[j for j,(x,y) in enumerate(P) if set(rows[x]).isdisjoint(rows[y]) and not legal(1<<j)]
    for a,b in combinations(opts,2):
        c=1<<a|1<<b
        if legal(c):rep[int(set(P[a]).isdisjoint(P[b]))].append(c)
    for c in rep[0]:
     for d in rep[1]:
        scores=[[read(col,g,m) for g,m in panel] for col in (c,d)];ns=[sum(v for v,(_,m) in zip(row,panel) if len(m)==1) for row in scores];
        if ns[0]!=ns[1]:continue
        matched+=1;sep=[(j,g,m) for j,(g,m) in enumerate(panel) if len(m)==2 and scores[0][j]!=scores[1][j]]
        if not sep:
          for col,row in zip((c,d),scores):matched_predictions[rows,col]=row
          continue
        j,g,m=sep[0];print('FROZEN prediction',rows,c,d,ns,g,m,[a[j] for a in scores], 'contrasts',len(sep),'matched pairs encountered',matched,flush=True)
        for col,row in zip((c,d),scores):assert row==[direct(rows,col,h,z) for h,z in panel]
        for p in permutations(range(5)):
         for flip in (False,True):
          rr=tuple(tuple(sorted(8-x if flip else x for x in rows[p[k]])) for k in range(5));rd=reader(rr);mm=tuple(sorted(p.index(k) for k in m));gg=9-g if flip else g
          for col,expected in zip((c,d),scores):
            new=sum(1<<k for k,(x,y) in enumerate(P) if col>>P.index(tuple(sorted((p[x],p[y]))))&1)
            assert rd(new,gg,mm)==expected[j]
        print('240 move verdicts and 480 relabeled verdicts verified');return
 print('inconclusive',len(seen),matched,'locked parent panels',len(matched_predictions),flush=True)
 for (rows,c),row in matched_predictions.items():assert row==[direct(rows,c,h,z) for h,z in panel]
 print('secondary audit: all',len(panel)*len(matched_predictions),'locked predictions agree')
if __name__=='__main__':run()
