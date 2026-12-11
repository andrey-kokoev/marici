"""PORT-CONT-01/02: named maximal row IDs are zero-based indices in data(code)[0]."""
import json
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
from ramsey37_pair_pruning import data, stages

root = Path(__file__).resolve().parents[2]
code = (root/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6').read_text().splitlines()[4]
assert code == json.loads((root/'voevodsky/results/ramsey_37_root_glue.json').read_text())['core_g6']
S,E,qs = data(code)
levels = list(stages(S,E,qs)); links = levels[2]
assert [len(e) for e in levels[:3]] == [923,96,18]
# Every independent set is contained in a maximal row. Check the blue bound
# directly on every independent core set, including those smaller than a four.
faces = {0}
for s in S:
    t=s
    while t:
        faces.add(t); t=(t-1)&s

def legal(rows):
    return all(q.bit_count()+sum(not q&r for r in rows)<=6 for q in faces)

classes=defaultdict(list); maximal=set()
for link in sorted(links):
    finishes=[]
    for other in sorted(links):
        family=tuple(sorted(link+other))
        if len(set(family))!=4 or not all(p in links for p in combinations(family,2)): continue
        if legal([S[i] for i in family]): finishes.append(other); maximal.add(family)
    classes[tuple(finishes)].append(link)
all_fills=set()
for family in maximal:
    for rows in product(*[[t for t in faces if t&s==t and legal([t]+[S[j] for j in family if j!=i])] for i in family for s in [S[i]]]):
        if legal(rows):all_fills.add(tuple(sorted(rows)))
assert len(all_fills)==6
print('6 total fillings;',len(maximal),'all-maximal;',len(classes),'classes')
singles={}
for finishes,group in classes.items():
    support=frozenset(i for pair in finishes for i in pair)
    singles.setdefault(support,[]).append(finishes)
    print(group,'->',finishes)
print('different live classes with same single-row list:',sum(len(v)*(len(v)-1)//2 for k,v in singles.items() if k))
