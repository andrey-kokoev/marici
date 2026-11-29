"""Strict four-parent diamond construction. Symbols for unknowns, no padding.
Local coordinates in each picture: row t starts with column j=0; 0<=j<=t.
Print a dictionary for exact recursive decoding. A rank names a reading, not
its position. The parent stencil and output address restore the positions."""
from fractions import Fraction
from math import gcd
from functools import reduce

base={}; names={}; parents={}; ids={}
for t in range(8):
 for j in range(t+1):
    if t==7:
        x=9+j;names[x]=f'u{j}?'
    else:
        d=min(t+1-j,8-(t+1-j));positive=d in (1,4);x=2*d-int(not positive);names[x]=str(d)+('+' if positive else '-')
    base[t,j]=x
layers=[base];depth=8
while depth>=3:
 prev=layers[-1];out={};used=set()
 for t in range(depth-2):
    for j in range(t+1):
        addr=((t,j),(t+1,j),(t+1,j+1),(t+2,j+1));q=tuple(prev[a] for a in addr);used.update(addr)
        if q not in ids:
            k=17+len(ids);ids[q]=k;parents[k]=q;names[k]=f'v{k}'
        out[t,j]=ids[q]
 assert set(prev)-used=={(depth-1,0),(depth-1,depth-1)}
 layers.append(out);depth-=2
for k,q in parents.items():
 z=tuple(Fraction(i,1+sum(q)) for i in (*q,1));assert sum(z)==1 and tuple(v/z[-1] for v in z[:-1])==q
print('Layer pictures (ordered by local row):')
for l,L in enumerate(layers):
 print('Layer',l)
 for t in range(8-2*l):print('  '*(7-2*l-t)+' '.join(names[L[t,j]] for j in range(t+1)))
print('Coordinate dictionary:')
for k,q in parents.items():print(names[k], '=', (*q,1),'/',1+sum(q))
print('base IDs:',names and {k:v for k,v in names.items() if k<17})
