"""Emit a fixed 3x4 / 4x3 incidence diagram; no graph search or external renderer."""
from pathlib import Path
from html import escape

base = Path(__file__).parent
splits = ['12|34', '13|24', '14|23']
flags = [(s, i) for s in range(3) for i in range(1, 5)]
colors = ['#225d88', '#78518a', '#367257']
nodes = {}
edges = []

def node(key, x, y, label, kind, row=None):
    nodes[key] = (x, y, label, kind, row)

def edge(a, b, color):
    edges.append((a, b, color))

for s, split in enumerate(splits):
    node(f'S{s}', 62, 88 + 48*(4*s+1.5), f'S{s+1}: {split}', 'root', s)
for i in range(1, 5):
    node(f'C{i}', 1050, 88+48*(3*(i-1)+1), f'C{i}', 'root')
for s,i in flags:
    j = 4*s+i-1
    t = 3*(i-1)+s
    l,m,r = f'L{s}{i}',f'M{s}{i}',f'R{i}{s}'
    block = next(pair for pair in splits[s].split('|') if str(i) in pair)
    mate, = [x for x in block if x != str(i)]
    node(l, 219, 88+48*j, f'(S{s+1}, {i})', 'leaf', s)
    node(m, 488, 88+48*j, f'{i} → {mate}', 'match', s)
    node(r, 885, 88+48*t, f'({i}, S{s+1})', 'leaf', s)
    for a,b in [(f'S{s}',l),(l,m),(f'C{i}',r),(r,m)]: edge(a,b,colors[s])
assert len({nodes[f'M{s}{i}'][2] for s,i in flags}) == 12
assert all(sum(b==f'M{s}{i}' for a,b,c in edges)==2 for s,i in flags)
# Mermaid's block grid fixes the two reading directions independently of edge layout.
lines=['block-beta','  columns 9']
for j,(s,i) in enumerate(flags):
    t,u = divmod(j,3); slots = [f'S{s}' if i==2 else None,None,f'L{s}{i}',None,f'M{s}{i}',None,f'R{t+1}{u}',None,f'C{t+1}' if u==1 else None]
    lines.append('  '+' '.join(f'{k}["{nodes[k][2]}"]' if k else 'space' for k in slots))
lines += [f'  {a} --> {b}' for a,b,c in edges]
(base/'transpose-leaf-reconciliation.mmd').write_text('\n'.join(lines)+'\n',encoding='utf-8')
# Self-contained SVG fallback. Right-side lines have arrowheads at the LEFT ends.
w={'root':100,'leaf':96,'match':90}
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 660" role="img" aria-labelledby="title desc"><title id="title">Three by four and four by three feed the same twelve directed pairs</title><desc id="desc">Three split references expand to four column leaves each on the left. Four column references expand to three split leaves each on the right. Both leaves meet at the directed pair in their shared split. Line crossings are not nodes.</desc><defs>']
for index,color in enumerate(colors):
    svg.append(f'<marker id="arrow{index}" viewBox="0 0 8 8" refX="8" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8Z" fill="{color}"/></marker>')
svg.append('</defs>')
for x,text in [(130,'3 splits × 4 columns →'),(488,'Same directed pair'),(945,'← 4 columns × 3 splits')]:
    svg.append(f'<text x="{x}" y="36" text-anchor="middle" font-size="19" font-weight="bold">{text}</text>')
svg.append('<text x="684" y="65" text-anchor="middle" font-size="14">← Look up partner in S</text>')
for a,b,color in edges:
    x,y,_,k,_=nodes[a]; X,Y,_,K,_=nodes[b]; sign=1 if X>x else -1
    x+=sign*w[k]/2; X-=sign*w[K]/2
    lookup = f' data-rule="{colors.index(color)+1}"' if a.startswith('R') else ''
    svg.append(f'<path{lookup} d="M{x} {y} C{(x+X)/2} {y}, {(x+X)/2} {Y}, {X} {Y}" fill="none" stroke="{color}" stroke-width="1.7" marker-end="url(#arrow{colors.index(color)})"/>')
for x,y,label,k,s in nodes.values():
    fill={'root':'#edf1f5','leaf':'white','match':'#fff1c7'}[k]; color='#37485a' if s is None else colors[s]
    svg.append(f'<rect x="{x-w[k]/2}" y="{y-15}" width="{w[k]}" height="30" rx="5" fill="{fill}" stroke="{color}"/><text x="{x}" y="{y+5}" text-anchor="middle" font-size="15">{escape(label)}</text>')
svg.append('</svg>')
legend = '<fieldset><legend>Trace the right-to-middle lookup connectors</legend><label><input type="radio" name="rule" value="all" checked>All rules</label>'
for s, split in enumerate(splits):
    pairs = ', '.join(nodes[f'M{s}{i}'][2] for i in range(1,5))
    legend += f'<label style="border-left:5px solid {colors[s]}"><input type="radio" name="rule" value="{s+1}">S{s+1}: {split} · {pairs}</label>'
legend += '</fieldset><p><b>Connector:</b> (column, split) → look up its partner. <b>Gold box:</b> i → j is the resulting directed pair. The lines bend because the right leaves are sorted by column and the boxes by split. Slopes and crossings are not extra operations.</p>'
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Reconcile the leaves</title><style>body{font:1rem/1.55 system-ui;color:#192f42;max-width:84rem;margin:1rem auto;padding:1rem}figure{margin:0;overflow:auto}svg{display:block;width:100%;min-width:58rem}figcaption{font-size:.95rem}fieldset{display:flex;flex-wrap:wrap;gap:.6rem;border:1px solid #cad6df}label{padding:.3rem;cursor:pointer}a{color:#20577c}</style><main><h1>Question: Where do the two readings meet?</h1><h2>Answer:</h2><p>Read inward from both sides. S₁, S₂, S₃ are the pair splits; C₁ through C₄ are the column references. The gold box i → j means “in this split, the partner of i is j.” It does not mean a red or blue edge.</p>'''+legend+'''<figure>'''+''.join(svg)+'''<figcaption>Example: the left leaf (S₂, 1) and the right leaf (1, S₂) meet at 1 → 3. The reverse 3 → 1 is a separate gold box. Crossings are not nodes.</figcaption></figure><h2>Unanswered:</h2><p>This layer reconciles addresses, not arbitrary cell readings or comparison witnesses. The twelve directed pairs are not nine configurations. To obtain the nine in the pairing model, select four boxes with each tail and each head used exactly once.</p><p><a href="transpose-leaf-reconciliation.mmd">Mermaid block diagram source</a> · <a href="nine-antipodal-pairings.html">Nine whole configurations</a></p></main><script>document.querySelector('fieldset').addEventListener('change',e=>{for(const p of document.querySelectorAll('path[data-rule]')){const selected=e.target.value===p.dataset.rule;p.style.opacity=selected||e.target.value==='all'?'1':'.09';p.style.strokeWidth=selected?'3':'1.7';}});</script></html>'''
(base/'transpose-leaf-reconciliation.html').write_text(page,encoding='utf-8')
