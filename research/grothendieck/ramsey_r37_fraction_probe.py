"""Check both directions of the miss-weight game on stored (3,6) cores.
An exact primal hit is a witness against ALL nonnegative weighted miss tests.
An iteration-limit return is not evidence for either direction."""
from pathlib import Path
import gzip
from math import gcd,lcm
from functools import reduce
DIR=Path(__file__).resolve().parents[1]/'chatgpt/ramsey'
def panel(n):
 if n==17:return (DIR/'pauli-realization-catalogues/r36_17.g6').read_text().splitlines()
 with gzip.open(DIR/'r36_16.g6.gz','rt') as f:return f.read().splitlines()
def data(line):
 n=ord(line[0])-63;v=range(n);bits=''.join(f'{ord(c)-63:06b}' for c in line[1:]);g=[0]*n
 for j in v:
    for i in range(j):
        if bits[j*(j-1)//2+i]=='1':g[i]|=1<<j;g[j]|=1<<i
 assert not any(g[i]&g[j] for j in v for i in range(j) if g[j]>>i&1)
 I=[0]
 for i in v:I += [s|1<<i for s in I if not s&g[i]]
 assert max(s.bit_count() for s in I)==5
 M=[s for s in I if all(s>>i&1 or s&g[i] for i in v)];I=I[1:];return I,M

def probe(line,goal,limit=1000):
 I,M=data(line);H=[[i for i,c in enumerate(M) if not c&s] for s in I];budget=[6-s.bit_count() for s in I];L=lcm(*range(1,max(len(I),len(M))+1));scores=[0]*len(M);cost=0;x=[0]*len(M);charged=[0]*len(I);y=[0]*len(I)
 for t in range(1,limit+1):
    lo=min(scores);opp=[i for i,s in enumerate(scores) if s==lo];step=L//len(opp)
    for i in opp:x[i]+=step
    if len(opp)==len(M):
        for j,h in enumerate(H):charged[j]+=step*len(h)
    else:
        idx=set(opp)
        for j,h in enumerate(H):charged[j]+=step*sum(i in idx for i in h)
    adv=[goal*v-t*L*b for v,b in zip(charged,budget)];best=max(adv)
    if best<=0:
        div=reduce(gcd,x);z=[goal*v//div for v in x];den=sum(x)//div
        assert sum(z)==goal*den and all(sum(u for u,c in zip(z,M) if not s&c)<=den*b for s,b in zip(I,budget));return 'fraction fits',t,den,[(c,u) for c,u in zip(M,z) if u]
    tests=[j for j,v in enumerate(adv) if v==best];step=L//len(tests)
    for j in tests:
        y[j]+=step;cost+=step*budget[j]
        for i in H[j]:scores[i]+=step
    if goal*min(scores)>cost:
        assert sum(v*b for v,b in zip(y,budget))==cost and all(goal*sum(v for v,s in zip(y,I) if not s&c)>cost for c in M)
        d=gcd(cost,min(scores));return 'excluded',t,cost//d,min(scores)//d
 return 'undecided',limit
if __name__=='__main__':
 import sys
 for n in (17,16):
    for i,s in enumerate(panel(n)[:int(sys.argv[1]) if len(sys.argv)>1 else 10]):print(n,i,probe(s,22-n,200),flush=True)
