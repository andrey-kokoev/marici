"""Exact maximum induced path, counted without reversal. Verify the legal inputs independently."""
from pathlib import Path
from collections import Counter
SRC=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r37_22.g6'

def decode(line):
 n=ord(line[0])-63;bits=''.join(f'{ord(c)-63:06b}' for c in line[1:]);assert n==22 and len(bits)>=n*(n-1)//2
 a=[0]*n
 for bit,(i,j) in zip(bits,((i,j) for j in range(n) for i in range(j))):
    if bit=='1':a[i]|=1<<j;a[j]|=1<<i
 return a

def independent(a,can,k):
 if not k:return True
 while can.bit_count()>=k:
    b=can&-can;can^=b
    if independent(a,can&~a[b.bit_length()-1],k-1):return True
 return False

def path_profile(a):
 full=(1<<len(a))-1;counts=Counter();w={}
 def visit(seq,last,allowed):
    if seq[0]<=last:counts[len(seq)]+=1;w.setdefault(len(seq),tuple(seq))
    moves=a[last]&allowed;future=allowed&~a[last]
    while moves:
        b=moves&-moves;moves^=b;j=b.bit_length()-1;seq.append(j);visit(seq,j,future);seq.pop()
 for i in range(len(a)):visit([i],i,full^(1<<i))
 k=max(counts);q=w[k];assert all(bool(a[v]>>u&1)==(j==i+1) for i,v in enumerate(q) for j,u in enumerate(q) if j>i)
 return k,counts[k],q
if __name__=='__main__':
 hist=Counter();unique=Counter();mult=[];sample={}
 for i,l in enumerate(SRC.read_text().splitlines()):
    a=decode(l);assert all(not (a[u]&a[v]) for u in range(22) for v in range(u) if a[u]>>v&1) and not independent(a,(1<<22)-1,7)
    k,num,w=path_profile(a);hist[k]+=1;unique[k]+=int(num==1);mult.append(num);sample.setdefault(k,(i,w,num))
 print('max length in sites',hist,'unique up to reversal',unique,'multiplicity range',min(mult),max(mult),'examples',sample)
