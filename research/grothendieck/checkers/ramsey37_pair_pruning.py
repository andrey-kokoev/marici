"""Local necessary edges for four ports; never enumerate four-port families."""
from pathlib import Path
from itertools import combinations


def data(code):
    n=ord(code[0])-63; bits=((ord(c)-63)>>k & 1 for c in code[1:] for k in range(5,-1,-1));adj=[0]*n
    for j in range(n):
        for i in range(j):
            if next(bits):adj[i]|=1<<j;adj[j]|=1<<i
    ss=[0]
    for i,a in enumerate(adj):ss += [s|1<<i for s in ss if not s&a]
    S=[s for s in ss if all(s>>i&1 or s&a for i,a in enumerate(adj))]
    F=[q for q in ss if q.bit_count()==5];M=[sum(1<<i for i,q in enumerate(F) if not s&q) for s in S];assert all(M)
    E={(i,j) for i,j in combinations(range(len(S)),2) if not M[i]&M[j]}
    return S,E,[q for q in ss if q.bit_count()==4]


def stages(S,E,qs):
    hit=[sum(1<<i for i,s in enumerate(S) if s&q) for q in qs]
    yield E
    while E:
        N=[0]*len(S)
        for i,j in E:N[i]|=1<<j;N[j]|=1<<i
        new=set()
        for i,j in E:
            c=N[i]&N[j];p=(1<<i)|(1<<j)
            if c.bit_count()<2:continue
            if any((p&h).bit_count()+min(2,(c&h).bit_count())<2 for h in hit):continue
            new.add((i,j))
        if new==E:break
        E=new
        yield E


def prune(S,E,qs):
    return [len(e) for e in stages(S,E,qs)]

if __name__=='__main__':
    codes=(Path(__file__).resolve().parents[2]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6').read_text().splitlines()
    for i,code in enumerate(codes,1):
        S,E,qs=data(code);print(i,'fives alone',prune(S,E,[]),'all fours',prune(S,E,qs))
        if i in (1,2):
            first=min(qs,key=lambda q:(prune(S,E,[q])[-1],q))
            second=min((q for q in qs if q!=first),key=lambda q:(prune(S,E,[first,q])[-1],q))
            print('greedy',[[v for v in range(17) if q>>v&1] for q in (first,second)],prune(S,E,[first,second]))
        if i==2:
            pair=[sum(1<<v for v in t) for t in [(7,12,14,16),(9,10,15,16)]]
            for q in ([pair[0]],[pair[1]],pair):print('named',prune(S,E,q))
