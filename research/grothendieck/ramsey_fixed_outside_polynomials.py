"""Closed finish polynomials at fixed outside size m <= 4 and d > m.

Generate the coefficient table on stdout with --coefficients. The bound d+q
requires each independent X to hit >= |X|-q distinct arm rows. Inclusion–
exclusion over failures gives T[m,q](d) = sum c[h,j]*binom(d,j)*h**(d-j).
The root cannot reach above d when d > m. Take adjacent differences in q to
get the coefficients of x**(d+q). No arm count is input to coefficient generation.
"""
from collections import Counter, defaultdict
from csv import DictReader, writer
from pathlib import Path
import argparse
import sys

from ramsey_fixed_outside_series import coefficients, evaluate, outside_graphs


def build_basis():
    result = {}
    for m in range(5):
        for q in range(m+1):
            terms = Counter()
            for ind in outside_graphs(m):
                terms.update(coefficients(ind, excess=q))
            result[m,q] = {key:c for key,c in terms.items() if c}
    return result


def load_basis():
    terms = defaultdict(dict)
    with Path(__file__).with_name('ramsey_fixed_outside_polynomials.csv').open(newline='') as f:
        for r in DictReader(f):
            m,q,h,j,c = (int(r[key]) for key in ('outside','excess','h','j','coefficient'))
            assert (h,j) not in terms[m,q]
            terms[m,q][h,j] = c
    assert set(terms) == {(m,q) for m in range(5) for q in range(m+1)}
    return terms


def finish_polynomial(terms, m, d):
    assert 0 <= m <= 4 and d > m
    previous = 0
    result = {}
    for q in range(m+1):
        current = evaluate(terms[m,q], d)
        assert current >= previous
        result[d+q] = current-previous
        previous = current
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--coefficients',action='store_true')
    args = parser.parse_args()
    if args.coefficients:
        out = writer(sys.stdout,lineterminator='\n')
        out.writerow(('outside','excess','h','j','coefficient'))
        for (m,q),terms in sorted(build_basis().items()):
            for (h,j),c in sorted(terms.items()):
                out.writerow((m,q,h,j,c))
    else:
        basis = load_basis()
        assert build_basis() == basis
        for m in range(5):
            print(8+m, finish_polynomial(basis,m,7))
