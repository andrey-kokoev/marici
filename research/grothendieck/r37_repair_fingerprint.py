"""Pre-mark gap fingerprint. Independent fives/sixes use only old path intervals and ports.
Classify why the fixed 88 nonempty panels agree, distinguishing one-link exchanges.
"""
from itertools import product
from r37_transfer_probe_v2 import *

def gapdata(rows,g):
    # Free path halves after selecting a subset U of ports. No port links applied yet.
    O=[];N=[];fl=3<<(g-1);left=(1<<g)-1;touch=sum(1<<i for i,r in enumerate(rows) if {g-1,g}&set(r))
    for u in range(32):
        f=511
        for i,r in enumerate(rows):
            if u>>i&1:f &= ~sum(1<<j for j in r)
        cap=lambda s:oldcan(s&left)+oldcan(s>>g)
        if cap(f)+u.bit_count()>=7:O.append(u)
        if cap(f&~fl)+u.bit_count()>=6:N.append(u)
    return touch,O,N

def fingerprint(data,c):
    touch,O,N=data;live=lambda u:not any(c>>k&1 and (u&e)==e for k,e in enumerate(ep));dead=any(map(live,O));F=[u for u in N if live(u)];D=tuple(sorted(u for u in F if not any(v!=u and v&u==v for v in F)))
    return touch,dead,D,c

def why(sig,m):
 t,dead,D,c=sig
 return ('flank' if t&m else 'old seven' if dead else 'unhit demand' if any(not(m&d) for d in D) else 'marked port link' if any(c>>k&1 and (m&e)==e for k,e in enumerate(ep)) else 'legal')

def effective(sig):
    t,dead,D,c=sig;free=31^t
    if dead:return None
    pool={u&free for u in D}
    if 0 in pool:return None
    demands=tuple(sorted(u for u in pool if not any(v!=u and v&u==v for v in pool)))
    forb=tuple(e for k,e in enumerate(ep) if c>>k&1 and e&free==e)
    return (demands,forb)

def main():
 seen={tuple(canon(tuple(r if k==i else s for k,s in enumerate(S)))) for i in range(5) for r in tri};cases=Counter();marks=Counter();gapstats=Counter();full=Counter();eff=Counter();memo={}
 for i,j in combinations(range(5),2):
  for x,y in product(tri,repeat=2):
    rows=tuple(x if k==i else y if k==j else s for k,s in enumerate(S));key=tuple(canon(rows))
    if key in seen:continue
    seen.add(key);rs,rd=repairs(rows)
    if not rs or not rd:continue
    gs=[gapdata(rows,g) for g in range(1,9)];sigs={c:[fingerprint(z,c) for z in gs] for c in rs+rd};sing={c:sum(why(z,1<<i)=='legal' for z in zs for i in range(5)) for c,zs in sigs.items()}
    for c,d in product(rs,rd):
        if sing[c]!=sing[d] or not any(why(z,m)=='legal' for z in sigs[c] for m in ep):continue
        swap=(c^d).bit_count()==2;cases[swap]+=1;diff=False
        for g,(C,D) in enumerate(zip(sigs[c],sigs[d]),1):
            gapstats[('old status differs' if C[1]!=D[1] else 'both old seven' if C[1] else 'same minimal demands' if C[2]==D[2] else 'different minimal demands')]+=1
            EC,ED=effective(C),effective(D);eff['both infeasible' if EC==ED==None else 'same effective formula' if EC==ED else 'different effective formulas']+=1
            for m in range(32):
                a,b=why(C,m),why(D,m);diff|=(a=='legal')!=(b=='legal');
                if m not in ep:continue
                assert (a=='legal')==(b=='legal');marks[a if a==b else 'different reasons']+=1
                for col,pred in ((c,a),(d,b)):
                    key2=(rows,col,g,m)
                    if key2 not in memo:memo[key2]=direct(rows,col,g,P[ep.index(m)])
                    assert memo[key2]==(pred=='legal')
        full[diff]+=1
 print('one-link exchange?',cases,'gap certificates',gapstats,'effective',eff,'marks',marks,'difference at any mark size?',full,'distinct direct checks',len(memo))
if __name__=='__main__':main()
