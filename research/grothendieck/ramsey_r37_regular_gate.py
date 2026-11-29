"""Uniform degree/edge gate before local miss budgets. On surviving regular
cores try the same local packing obstruction at every site: it needs exactly
6-d(v) contacts from independent five-sets; two contacts cannot miss the same
independent five-set. Repeated rows are allowed when self-compatible."""
from itertools import combinations_with_replacement
from collections import Counter
from ramsey_r37_fraction_probe import panel,data

def graph(line):
 n=ord(line[0])-63;g=[0]*n;s=''.join(f'{ord(c)-63:06b}' for c in line[1:]);
 for j in range(n):
    for i in range(j):
        if s[j*(j-1)//2+i]=='1':g[i]|=1<<j;g[j]|=1<<i
 return g

def gate(line):
 g=graph(line);I,_=data(line);F=[s for s in I if s.bit_count()==5];bad={r:sum(1<<i for i,s in enumerate(F) if r&s==0) for r in F};demand=[6-x.bit_count() for x in g]
 def fits(rows,q,used=0):
    if not q:return True
    return any(fits(rows[i:],q-1,used|bad[r]) for i,r in enumerate(rows) if not used&bad[r])
 return tuple(v for v,q in enumerate(demand) if not fits([r for r in F if r>>v&1],q))
if __name__=='__main__':
 e=lambda s:sum(x.bit_count() for x in graph(s))//2
 print('17-site lower edge bound',min(map(e,panel(17))))
 P=panel(16);indices=[i for i,s in enumerate(P) if e(s)==33];fails=[len(gate(P[i])) for i in indices];print('33-edge cores',len(indices),'obstructed site counts',Counter(fails),'survivors',[i for i,n in zip(indices,fails) if not n])
