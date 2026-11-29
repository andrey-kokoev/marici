"""Seek one counterexample, not a census. Path indices are distances from marked end.
A 22-site record supplies only a legal 17-site input; no outside link used by scoring.
"""
from itertools import combinations
from r37_chart_reach import decode,SRC,path_profile
from collections import Counter

def bits(t):return sum(1<<i for i in t)
def ind(a,t):return all(not(a[i]>>j&1) for i,j in combinations(t,2))
def attachments(a):
 six=[bits(t) for t in combinations(range(17),6) if ind(a,t)]
 assert all(not ind(a,t) for t in combinations(range(17),7))
 assert all(not all(a[i]>>j&1 for i,j in combinations(t,2)) for t in combinations(range(17),3))
 ok={}
 for y in range(2,12):
    for ports in range(32):
        m=1|(1<<y)|(ports<<12);N=[v for v in range(17) if m>>v&1]
        if ind(a,N) and all(m&q for q in six):ok.setdefault(y,[]).append(ports)
 return six,ok

def verify(a,y,p):
 m=1|1<<y|p<<12;b=[v|((m>>i&1)<<17) for i,v in enumerate(a)]+[m];r=range(18)
 assert not any(ind(b,t) for t in combinations(r,7)) and not any(all(b[i]>>j&1 for i,j in combinations(t,2)) for t in combinations(r,3))

def main():
 lines=SRC.read_text().splitlines();tested=0
 for idx,l in enumerate(lines):
    G=decode(l);k,num,path=path_profile(G)
    if k!=12:continue
    for endpoints in (path,path[::-1]):
     for U in combinations(sorted(set(range(22))-set(path)),5):
        V=tuple(endpoints)+U;a=[bits(j for j,w in enumerate(V) if G[v]>>w&1) for v in V];six,ok=attachments(a);tested+=1
        if len(ok)>1:
            print('record',idx,'order',V,'parents tested',tested,'independent sixes',len(six),'solutions',ok)
            print('port supports',[[i for i in range(12) if a[j]>>i&1] for j in range(12,17)],'port links',[(i-12,j-12) for i,j in combinations(range(12,17),2) if a[i]>>j&1]);
            for y,ps in ok.items():verify(a,y,ps[0])
            joint=set.intersection(*(set(ps) for ps in ok.values()));print('shared port masks',sorted(joint))
            for p in joint:
                for y in ok:verify(a,y,p)
            return
 raise AssertionError('no witness in sampled cores')
if __name__=='__main__':main()
