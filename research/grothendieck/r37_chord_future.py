"""Unrestricted extensions of the two fixed 18-site children. Old pairs never change."""
from itertools import combinations
from math import comb
from r37_first_chord import bits

def seed(y,ports=25):
 s=[[1,4,7,10],[2,5,8,11],[0,3,6,9],[1,4,7,9,11],[1,4,6,8,11]];a=[0]*17
 for i,j in [(i,i+1) for i in range(11)]+[(j,12+i) for i,row in enumerate(s) for j in row]+[(13,14)]:a[i]|=1<<j;a[j]|=1<<i
 return attach(a,1|1<<y|ports<<12)
def attach(a,m):return [v|((m>>i&1)<<len(a)) for i,v in enumerate(a)]+[m]
def supports(a):
 ind=[]
 def visit(left,m):
    ind.append(m)
    while left:
        b=left&-left;left-=b;visit(left&~a[b.bit_length()-1],m|b)
 visit((1<<len(a))-1,0);assert max(m.bit_count() for m in ind)<=6
 six=[m for m in ind if m.bit_count()==6];return [m for m in ind if all(m&q for q in six)]

def audit(a):
 for r in (3,7):
    for t in combinations(range(len(a)),r):assert not all(bool(a[i]>>j&1)==(r==3) for i,j in combinations(t,2))
if __name__=='__main__':
 for y in (3,5):
    a=seed(y);audit(a);L=supports(a);print(y,'first moves',len(L),flush=True)
    # Fix the order of new vertices by their supports on the original 18; ties permitted.
    counts=[0]*5;witness={}
    def search(a,path):
        k=len(path);counts[k]+=1;witness.setdefault(k,path)
        if k>=4:return
        for m in supports(a):
            if path and m%2**18<path[-1]%2**18:continue
            search(attach(a,m),path+[m])
    search(a,[]);k=max(witness);w=witness[k];b=a
    for m in w:b=attach(b,m)
    audit(b);print('counts',counts,'max',len(b),'witness',w,flush=True)
 # Independent census of every first attachment touching endpoint 0 with one or two extra path links.
 parent=[r%2**17 for r in seed(3)[:-1]]
 for chords in (1,2):
    seen=[0]*6
    def dfs(a,k):
        seen[k]+=1
        if k==5:return
        for m in supports(a):
            if k==0 and not (m&1 and (m%4096).bit_count()==chords+1):continue
            dfs(attach(a,m),k+1)
    dfs(parent,0);print('first chord budget',chords,'ordered extension counts',seen)
    assert seen==([1,10,0,0,0,0] if chords==1 else [1,40,202,164,6,0])
 # Positive 22-site certificate; verify induced parent, first move and every forbidden set.
 from r37_chart_reach import SRC,decode
 G=decode(SRC.read_text().splitlines()[52]);audit(G);V=(18,15,2,20,17,3,4,16,21,1,14,19,0,6,7,8,11)
 assert parent==[bits(i for i,j in enumerate(V) if G[x]>>j&1) for x in V];N=[i for i,j in enumerate(V) if G[5]>>j&1];assert N==[0,2,9,11,12];print('three-chord first move extending to 22:',N)
