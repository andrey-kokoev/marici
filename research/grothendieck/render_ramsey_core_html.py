"""Render the checked-in factor table to standalone HTML; no dependencies."""
from html import escape
from pathlib import Path
import re
from math import prod

base = Path(__file__).with_name('ramsey_factorized_core.md')
sup = '⁰¹²³⁴⁵⁶⁷⁸⁹'

def parse(cell):
    if cell == '—': return None
    factors = [re.fullmatch(fr'(\d+)([{sup}]*)', s) for s in cell.split('·')]
    return prod(int(f[1]) ** int(f[2].translate(str.maketrans(sup,'0123456789')) or 1) for f in factors)

sections = base.read_text(encoding='utf-8').split('\n## ')
def rows(section):
    data = [[s.strip() for s in line.strip('|').split('|')] for line in section.splitlines() if re.match(r'\| \d+ \|',line)]
    assert [int(r[0]) for r in data] == list(range(1,24)) and all(len(r)==6 for r in data)
    return data

totals, gains = map(rows,sections[1:3])
for total,gain in zip(totals,gains):
    acc=0
    for t,g in zip(total[1:],gain[1:]):
        if g=='—': assert t=='—'; continue
        acc+=parse(g); assert acc==parse(t)

def case_expansion():
    cases = [(1,'Five-cycle',72,11,'2²·11'), (2,'Two separate edges',45,32,'2⁴·5'),
             (2,'Four-vertex path',180,31,'2·5·31'), (2,'Four-cycle',45,18,'3²·5'),
             (3,'One edge and one isolated label',60,66,'2²·5·11'), (3,'Three-vertex path',60,21,'2·5·7')]
    out=['<details class="split"><summary><b>13,842 = 2·3²·769</b><br>1 positive neighbor: 72 × 11 = 792<br>2 positive neighbors: 15 × 522 = 7,830<br>3 positive neighbors: 10 × 522 = 5,220</summary><div class="case-body"><table><caption>Root 7: A = positive neighbors; B = negative neighbors</caption><thead><tr>']
    for label in ['A size','B shape','Starts × ways','Count ÷ 18','Factors']:
        out.append(f'<th scope="col">{label}</th>')
    out.append('</tr></thead><tbody>'); total=0
    for a,shape,starts,attachments,factors in cases:
        count=starts*attachments; term=parse(factors); assert 18*term==count
        total+=count
        out.append(f'<tr><td>{a}</td><th scope="row">{shape}</th><td>{starts}×{attachments}</td><td>{term}</td><td>{factors}</td></tr>')
    assert total==13842
    out.append(f'</tbody><tfoot><tr><th scope="row" colspan="3">{total:,} ÷ 18</th><td>{total//18}</td><td></td></tr></tfoot></table>')
    out.append('<p><b>1 neighbor:</b> 6 choices of neighbor × 12 cycles = 72 starts. Each has 11 finishes.</p><p><b>2 neighbors:</b> 15 choices of a pair. Each gives 3×32 + 12×31 + 3×18 = 522 fillings.</p><p><b>3 neighbors:</b> 10 ways to split six labels into two triples. Either triple can be the neighbors: 2×(3×66 + 3×21) = 522 fillings per split.</p><p>Divide each case by 18: 44 + 435 + 290 = 769.</p></div></details>')
    return ''.join(out)

def table(data,delta):
    title='Gains from the left' if delta else 'Cumulative survivor counts'
    out=['<div class="scroll" tabindex="0" aria-label="'+title+'"><table><caption>'+title+'</caption><thead><tr><th scope="col">Labels</th><th scope="col">Row cube</th>']
    for k in range(3,8):
        label='At most 2' if k==3 else f'Exactly {k-1}'
        out.append(f'<th scope="col">(3,{k})'+(f'<small>{label}</small>' if delta else '')+'</th>')
    out.append('</tr></thead><tbody>')
    for row in data:
        n=int(row[0]);out.append(f'<tr><th scope="row">{n}</th><td>2<sup>{n-1}</sup></td>')
        for k,c in enumerate(row[1:],3):
            x=parse(c);css='diag' if delta and k>3 and n==k-1 else 'zero' if x==0 else ''
            text=escape(c).replace('·','·<wbr>');tip='Not computed' if x is None else f'{x:,} labeled fillings'
            if n==7 and k==4:
                assert x==18*sum([44,80,310,45,220,70])
                text=case_expansion()
            out.append(f'<td class="{css}" title="{tip}">{text}</td>')
        out.append('</tr>')
    return ''.join(out)+'</tbody></table></div>'

page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Ramsey Layer 0 | Labeled fillings</title>
<style>
:root{color-scheme:light}body{margin:12px;color:#111;background:#fff;font:14px/1.3 Arial,sans-serif}h1{font-size:20px}h2{font-size:16px}.scroll,.case-body{overflow-x:auto}table{border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{border:1px solid #aaa;padding:3px 6px;text-align:right;vertical-align:top}th{color:#000;background:#eee}caption{text-align:left;font-weight:bold;padding:4px 0}small{display:block}.diag{font-weight:bold}summary{cursor:pointer}main>details{margin-top:10px}.split{text-align:left}.case-body{max-width:min(30rem,80vw)}.case-body table{font-size:12px}.case-body th,.case-body td{padding:2px 4px}.case-body tbody th{text-align:left;font-weight:normal}.case-body caption{font-weight:normal}
</style>
<main><h1>Ramsey Layer 0: labeled fillings</h1><p>Columns show gains by largest all-negative set size. The cube is not part of the sum. — = not computed.</p>'''+table(gains,True)+'''<details><summary>Show cumulative totals</summary><p>Each total is the sum of the cases to its left, including its own case and excluding the cube.</p>'''+table(totals,False)+'''</details></main></html>'''
base.with_suffix('.html').write_text(page,encoding='utf-8')
