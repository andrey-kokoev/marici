"""Rotate the same diamond stencil about each corner. Trace distinct input
ADDRESSES (not sign statistics) through a fixed or parallel corner schedule.
Three final cells cannot take a four-parent step in any orientation."""
from itertools import product

def triangle(n):return {(n-b-c,b,c) for b in range(n+1) for c in range(n+1-b)}
def parents(p,k):
 a,b,c=k,(k+1)%3,(k+2)%3
 def plus(i,j):
    t=list(p);t[i]+=1;t[j]+=1;return tuple(t)
 return [plus(a,a),plus(a,b),plus(a,c),plus(b,c)]

def trace(sched):
 n=7;D={p:{p} for p in triangle(n)};counts=[]
 for ks in sched:
    n-=2;D={p:set.union(*(D[q] for k in ks for q in parents(p,k))) for p in triangle(n)};counts.append(len(set.union(*D.values())))
 return counts,D
if __name__=='__main__':
 for k in range(3):
    cs,D=trace([[k]]);base=set.union(*D.values());print('one view','ABC'[k],len(base), 'row indices present',[j for j in range(8) if (0,7-j,j) in base])
 for schedule in [((0,),(1,),(2,)),((0,1),)*3,((0,1,2),)*3]:
    counts,D=trace(schedule);print(schedule,counts,'terminal input counts',[(p,len(v)) for p,v in sorted(D.items())]);
 for seq in product(range(3),repeat=3):assert trace([[k] for k in seq])[0][-1]<=34
 for pair in [(0,1),(1,2),(2,0)]:assert trace([pair]*3)[0]==[35,33,30]
 counts,D=trace([(0,1,2)]*3);assert counts==[36]*3
 for p,v in sorted(D.items()):print('terminal',p,'sees row indices',[j for j in range(8) if (0,7-j,j) in v])
