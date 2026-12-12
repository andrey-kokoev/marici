"""Minimum old landmarks whose old edge colors distinguish a witness row."""
from itertools import combinations
from check_24_peak_embedding import m, edge

vs=range(17); new=sorted(set(range(24))-set(m))
# A landmark has three outcomes: self, Y, N. No coordinates or distances.
words=[[2 if i==j else int(edge(m[i],m[j])) for j in vs] for i in vs]
rows=[[edge(v,m[i]) for i in vs] for v in new]
def min_marks(labels):
    diffs={sum(1<<k for k in vs if words[i][k]!=words[j][k]) for i,j in combinations(vs,2) if labels[i]!=labels[j]}
    for n in range(18):
        for marks in combinations(vs,n):
            mask=sum(1<<k for k in marks)
            if all(mask&d for d in diffs):return marks
for v,row in zip(new,rows):print(v,min_marks(row))
print('shared landmarks:',min_marks(list(zip(*rows))))
