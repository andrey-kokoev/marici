"""Common global obstruction for every root passing both local gates. A true
four-cycle through v has one opposite site u in B. Its two intermediate sites
are a pair among the 6-deg_B(u) common partners of u and v."""
from collections import Counter
from math import comb
from ramsey_r37_two_site_gate import panel,graph,gate,audit

def main():
 p=panel(16);profile=Counter();remaining=[]
 for i,s in enumerate(p):
    g=graph(s);degrees=[m.bit_count() for m in g]
    if sum(degrees)!=66 or gate(s) or audit(s):continue
    c=sum(comb(6-d,2) for d in degrees);profile[c]+=1;remaining.append((i,sorted(Counter(degrees).items()),c))
 assert set(profile)=={14} and 23*14%4==2
 print('surviving cores, degrees, rooted cycle count:',remaining,'sum of incidences',23*14)
if __name__=='__main__':main()
