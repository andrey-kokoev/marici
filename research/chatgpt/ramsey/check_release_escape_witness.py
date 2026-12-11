"""Read uniform contacts of every completed minimum row; test which batch
words and mutual signs permit a minimum+one companion at fixed first mask."""
from itertools import combinations as K,product
from collections import Counter
from pysat.card import CardEnc,EncType
from check_minimum_release_batches import problem,run

def audit(via):
    g=run(via,False);F=set.intersection(*g[24:]);V=set(range(28));B=range(24,28);s,v=problem(g,1);rows=[];masks=[]
    with s:
        for d in range(len(F)+1):
            for m in K(sorted(F),d):
                a=[v[i,28]*(-1 if i in m else 1) for i in F];hit=False
                while s.solve(assumptions=a):
                    z=set(s.get_model());r={i for i in V if v[i,28] in z};rows.append(r);hit=True;s.add_clause([v[i,28]*(-1 if i in r else 1) for i in V])
                if hit:masks.append(m)
            if rows:break
    H=set.intersection(*rows);M=V-set.union(*rows);t=(0,1,24) if via==(3,5) else (2,3,24);assert set(t)<=H and all(j in g[i] for i,j in K(t,2));assert {25,26,27}<=M and all(j not in g[i] for i,j in K((25,26,27),2));print(via,'minimum rows',len(rows),'codes',Counter(tuple(int(v in r) for v in B) for r in rows));
    s,v=problem(g,2);count=Counter()
    with s:
        s.append_formula(CardEnc.atmost([-v[i,29] for i in F],d+1,top_id=max(v.values()),encoding=EncType.seqcounter).clauses)
        for m in masks:
            a=[v[i,28]*(-1 if i in m else 1) for i in F]
            for code in product((0,1),repeat=3):
                for bit in (False,True):
                    if s.solve(assumptions=a+[v[i,29]*(2*b-1) for i,b in zip(B,(*code,0))]+[v[28,29]*(1 if bit else -1)]):count[code,bit]+=1
        exact=Counter();classified=[]
        for r in rows:
            a=[v[i,28]*(1 if i in r else -1) for i in V]; word=[v[i,29]*(1 if i==25 else -1) for i in B]
            if s.solve(assumptions=a+word):exact['0100']+=1
            elif s.solve(assumptions=a):exact['other word only']+=1
            else:
                exact['none at minimum+one']+=1;classified.append((r,False));continue
            classified.append((r,True))
        print('fixed full row',exact)
    print('companion (word without 27, mutual sign) -> number of first masks',count)
    return g,F,classified
if __name__=='__main__':
    for via in ((3,5),(4,4)):audit(via)
