"""Check the neighborhood bounds and a balanced, saturated nonconference example."""
from collections import Counter
from itertools import combinations

from check_diagonal_balance_filter import conference
from check_diagonal_forcing import rows
from check_frontier_diagonal_full_tour import state, graph, up


def variation(g, pair_cap, mixed_cap):
    # Twice the deviation of the Y degree from half of all contacts.
    n = len(g)
    delta = {i:2*len(g[i])-n+1 for i in g}
    totals = Counter()
    for i,j in combinations(g,2):
        a,b = (g[i],g[j]) if j in g[i] else (set(g)-g[i]-{i}, set(g)-g[j]-{j})
        c = len(a & b)
        # Each mixed set avoids both monochromatic (k-1)-cliques.
        assert max(0,max(len(a),len(b))-1-mixed_cap) <= c <= pair_cap
        totals[i] += c
        totals[j] += c
    for i in g:
        # Subtract the Y degree sum outside the Y neighborhood from that inside.
        signed = sum(d if j in g[i] else -d for j,d in delta.items() if j != i)
        assert 4*totals[i] == (n-1)*(n-5)+delta[i]**2+2*signed
    assert 4*sum(totals.values()) == n*(n-1)*(n-5)+3*sum(d*d for d in delta.values())
    return Counter((n-1)*pair_cap-totals[i] for i in g)


def audit(g, k, degree_cap, pair_cap):
    # Caps are R(k-1,k)-1 and R(k-2,k)-1. For k=3 use R(1,3)=1.
    assert next(rows(g,(k,k)), None) is None  # Also checks the old cliques.
    n = len(g)
    t = (n-1)//4
    assert n == 4*t+1 and all(len(ns) == 2*t <= degree_cap for ns in g.values())
    hist = Counter()
    for i,j in combinations(g,2):
        y = j in g[i]
        same = len(g[i] & g[j]) if y else len(set(g)-{i,j}-g[i]-g[j])
        assert same <= pair_cap
        hist[same] += 1
    # Double counting two-step Y paths: a nonedge has one more common Y
    # neighbor than common N neighbors at this degree.
    assert sum(c*f for c,f in hist.items()) == (t-1)*sum(hist.values())
    assert conference(g) == (set(hist) == {t-1})
    unused = variation(g, pair_cap, {3:1,4:5,5:17}[k])
    assert unused == {(n-1)*(pair_cap-t+1):n}
    print(n, 'degree slack',degree_cap-2*t,'mean pair slack',pair_cap-t+1,
          'same-color common neighbors',dict(sorted(hist.items())))


def run():
    seed = {i:{(i-1)%5,(i+1)%5} for i in range(5)}
    h = graph(up(up(state(seed,(0,1),None))))
    audit(seed,3,2,0)
    audit(h,4,8,3)
    # A translation-invariant example. Multiplication by 6 exchanges Y and N.
    distances = (1,2,3,5,8,13,14,15,17)
    g = {i:{(i+s*d)%37 for s in (-1,1) for d in distances} for i in range(37)}
    assert all((j in g[i]) != (6*j%37 in g[6*i%37]) for i,j in combinations(g,2))
    assert not conference(g)
    audit(g,5,24,13)
    from check_diagonal_55_filter import family, joined
    for name, parent in family(seed,(0,1))[2].items():
        child = joined(parent)
        assert next(rows(child,(5,5)), None) is None
        unused = variation(child,13,17)
        print(name, '28 sites: unused per site', sorted(unused.items()),
              'total over unordered pairs', sum(k*v for k,v in unused.items())//2)


if __name__ == '__main__':
    run()
