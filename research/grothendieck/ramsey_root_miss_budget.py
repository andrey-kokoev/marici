"""Integer miss budgets for existence, not labeled counts, at a (3,k) root.
Test on C5 and all eight-site (3,4)-legal B cores for k=5."""
from itertools import combinations_with_replacement
from ramsey_r35_root_contacts import cores

def budget(g,k):
 n=len(g);I=[m for m in range(1<<n) if all(not(g[i]&m) for i in range(n) if m>>i&1)];assert all(s.bit_count()<=k-2 for s in I)
 M=[r for r in I if not any(r!=s and r&s==r for s in I)]
 for a in range(k-1,-1,-1):
    for p in combinations_with_replacement(M,a):
        if all(sum(not(s&r) for r in p)<=k-1-s.bit_count() for s in I):return len(M),a,p
if __name__=='__main__':
 g=[(1<<((i+1)%5))|(1<<((i-1)%5)) for i in range(5)];print('C5:',budget(g,4))
 for code,g in sorted(cores().items()):print('eight-site core',code,budget(g,5))
