"""Sparse replay of the existing six-port integer certificate; stop at first valid bound.
No search over assignments of supports. Writes receipts for the independent verifier.
"""
import gzip
import hashlib
import json
from pathlib import Path
import sys

from ramsey_bound_five_count import decode
from ramsey_gain_antichain import independent


def receipt(g):
    n = len(g)
    sets = sorted(x for x in independent(g) if x.bit_count() == 5)
    rows = [[j for j, t in enumerate(sets) if not s & t] for s in sets]
    scale = n**5
    divisor = max(map(len, rows))**2
    z = [0]*len(sets)
    for step in range(n**3 + 1):
        cover = [sum(z[i] for i in r) for r in rows]
        m, total = min(cover), sum(z)
        if total < 6*m:
            return {'weights': {str(t): w for t, w in zip(sets,z) if w},
                    'denominator': m, 'numerator': total, 'ratio': total/m}, step
        deficit = [max(0, scale-v) for v in cover]
        z = [max(0, w + (sum(deficit[i] for i in r)-scale//n)//divisor)
             for r,w in zip(rows,z)]
    raise ValueError('no certificate')


def main(dest):
    source = Path(__file__).resolve().parents[1]/'chatgpt/ramsey/r36_16.g6.gz'
    records = []
    with gzip.open(source, 'rt', encoding='ascii') as f:
        for i, line in enumerate(f,1):
            s = line.strip(); g = decode(s)
            if sum(x.bit_count() for x in g) != 66: continue
            cert, step = receipt(g)
            records.append(dict(graph6=s, source_index=i, cert=cert, steps=step))
    dest.write_text(json.dumps(dict(source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                                    records=records),separators=(',',':'))+'\n')
    print('certificates:',len(records),'max updates:',max(r['steps'] for r in records))

if __name__ == '__main__': main(Path(sys.argv[1]))
