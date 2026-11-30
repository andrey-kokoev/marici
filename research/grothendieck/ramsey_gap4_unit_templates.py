"""Four-spare-unit templates with a distinguished positive step of 1."""
from itertools import combinations

from ramsey_affine13_short_records import fixed_graphs


def templates(n):
    assert n%2==0 and n>=4
    m = n//2
    if m<7:
        return set()
    t,k = divmod(m-2,4)
    evens = (2*t,2*t+2) if k==0 else (2*t+2,)
    odd = m if m%2 else m-1
    result = {tuple(sorted((1,*extra,*end)))
              for size in range(1,len(evens)+1) for extra in combinations(evens,size)
              for end in ((),(odd,))}
    if m%2==0:
        result |= {(1,m-2),(1,m-2,m)}
    return result


if __name__=='__main__':
    for n in range(4,25,2):
        actual = {tuple(d for d in range(1,n//2+1) if adj[0]>>d&1)
                  for a,adj in fixed_graphs(n,[(1,1)]) if 2*a==n-4 and adj[0]&2}
        expected = templates(n)
        assert actual==expected,(n,actual-expected,expected-actual)
        print(n,sorted(actual))
