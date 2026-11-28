"""Derive decoding shifts by polynomial Euclid; compare every red pentagon shape."""
from itertools import combinations
from collections import Counter
n=13;M=1<<n|1
bits=lambda p:[i for i in range(p.bit_length()) if p>>i&1]
def div(a,b):
 q=0
 while a and a.bit_length()>=b.bit_length():
    j=a.bit_length()-b.bit_length();a^=b<<j;q^=1<<j
 return q,a
def mul(a,b):
 r=0
 for j in bits(b):r^=a<<j
 return r
def inverse(p):
 a,b=M,p;x,y=0,1;trace=[]
 while b:
    q,r=div(a,b);trace.append(bits(q));a,b=b,r;x,y=y,x^mul(q,y)
 assert a==1 and div(mul(p,x),M)[1]==1;return div(x,M)[1],trace
def key(t):return min(tuple(sorted((x+a)%n for x in t)) for a in range(n))
shapes={key(t) for t in combinations(range(n),5) if all(sum((y-x)%n in {1,5,8,12} for y in t)==2 for x in t)}
for t in sorted(shapes):
 d,_=inverse(sum(1<<x for x in t));print('shape, inverse weight',t,d.bit_count())
p=sum(1<<x for x in (0,1,2,3,8));i,tr=inverse(p);print('quotient exponent lists',tr,'shifts',bits(i))
