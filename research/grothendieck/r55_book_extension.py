"""Can one arbitrary new point preserve the triangle book cap of four?
Input: https://users.cecs.anu.edu.au/~bdm/data/r55_42some.g6 (328 representatives).
Old saturated triangles give ternary clauses, independent of any placement symmetry.
If these alone do not reject, test other roots separately before claiming an extension.
"""
from itertools import combinations
from pathlib import Path
from hashlib import sha256
from collections import Counter
from pysat.solvers import Glucose4

def audit(clauses):
    # Exhaustive split on a single point's label. No SAT library in this check.
    pos=[sum(1<<(x-1) for x in c) for c in clauses if c[0]>0];neg=[sum(1<<(-x-1) for x in c) for c in clauses if c[0]<0]
    def visit(a,b):
        while True:
            prev=a|b
            for family,yes,no in ((pos,a,b),(neg,b,a)):
                for mask in family:
                    if mask&yes:continue
                    left=mask&~no
                    if not left:return 1
                    if left&(left-1)==0:
                        if family is pos:a|=left
                        else:b|=left
            if a&b:return 1
            if prev==a|b:break
        free=((1<<42)-1)&~(a|b);assert free,'satisfying complete assignment';bit=free&-free
        return visit(a|bit,b)+visit(a,b|bit)
    return visit(0,0)

def constraints(line):
    n=ord(line[0])-63;assert n==42
    bits=''.join(f'{ord(c)-63:06b}' for c in line[1:]);a=[0]*n
    for bit,(i,j) in zip(bits,((i,j) for j in range(n) for i in range(j))):
        if bit=='1':a[i]|=1<<j;a[j]|=1<<i
    clauses=[];full=(1<<n)-1
    for bit in (0,1):
        N=a if bit else [full^x^(1<<i) for i,x in enumerate(a)]
        for i,j,k in combinations(range(n),3):
            if (N[i]>>j & N[i]>>k & N[j]>>k & 1):
                C=N[i]&N[j]&N[k];assert C.bit_count()<=4
                if C.bit_count()==4:clauses.append([(-1 if bit else 1)*(v+1) for v in (i,j,k)])
    return clauses

if __name__=='__main__':
    b=Path(__file__).with_name('r55_42some.g6').read_bytes();assert sha256(b.replace(b'\r\n',b'\n')).hexdigest()=='067902e853d87b49bcef0d1d4c0e3bbadd238ee18bc65341b079a3ca4780eccb'
    counts=Counter();sizes=[];leaves=[]
    for line in b.decode().splitlines():
        clauses=constraints(line);sizes.append(len(clauses))
        with Glucose4(bootstrap_with=clauses) as s:counts[s.solve()]+=1
        leaves.append(audit(clauses))
    print('representatives',sum(counts.values()),'SAT?',counts,'clause range',min(sizes),max(sizes),'proof leaf range',min(leaves),max(leaves))
