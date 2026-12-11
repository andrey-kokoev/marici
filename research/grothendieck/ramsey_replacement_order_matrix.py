"""Usage: python3 ramsey_replacement_order_matrix.py SMALL_DIR CACHE_DIR > matrix.html
SMALL_DIR/s1 .. s12: output of `nauty-geng -tq N | ./scan N` for each N.
CACHE_DIR/run13/s0..31: full flags; run14/s0..31: hard-only flags.
"""
from collections import Counter
from pathlib import Path
import sys


def matrix(small, cache):
    first = {(1, 1): 0}  # empty graph
    rows = {}
    for n in range(1, 15):
        hard = set()
        files = [small/f's{n}'] if n <= 12 else [cache/f'run{n}'/f's{i}' for i in range(32)]
        for path in files:
            with path.open() as f:
                a,b,_ = map(int,next(f).split()); assert (a,b)==(0,0)
                for line in f:
                    a,b,flag = map(int,line.split()); assert 0<b<=a and flag in (2,4,6)
                    first.setdefault((a,b), n)
                    if flag & 4: hard.add((a,b))
        # Order 14 is hard-only. That is sufficient for this final row, not for row 15.
        rows[n] = Counter(first[p] for p in hard)
    return rows


def html(rows):
    print('''<!doctype html><meta charset="utf-8"><title>Minimum replacement order</title>
<style>body{font:16px system-ui;margin:2rem}table{border-collapse:collapse}th,td{padding:.4em;text-align:right;border:1px solid #bbb}td{font-variant-numeric:tabular-nums}.na{background:#eee}</style>
<h1>Source order × minimum witness order</h1><p>Rows: order of a hard source graph. Columns: minimum order of any triangle-free graph realizing the same pair. Each cell counts distinct pairs. Blue intensity is proportional to the share of its row. Gray cells are impossible. Hover for percentages.</p>''')
    print('<table><tr><th>Source ↓ / minimum →</th>'+''.join(f'<th>{m}</th>' for m in range(1,15))+'<th>Total</th></tr>')
    for n,row in rows.items():
        total=sum(row.values());print(f'<tr><th>{n}</th>',end='')
        for m in range(1,15):
            if m>n: print('<td class="na">—</td>',end=''); continue
            v=row[m];p=v/total if total else 0
            print(f'<td style="background:rgba(0,110,220,{p:.5f})" title="{v:,} of {total:,}">{v:,}</td>'.replace(f'{total:,}"',f'{total:,} ({100*p:.2f}%)"' if total else f'{total:,}"'),end='')
        print(f'<th>{total:,}</th></tr>')
    print('</table>')


if __name__=='__main__':html(matrix(*map(Path,sys.argv[1:])))
