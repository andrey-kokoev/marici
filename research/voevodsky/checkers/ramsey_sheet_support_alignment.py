"""Can a single change of column names carry the literal separated triples into actual graph rows? Give the hypothesis every column permutation and arbitrary row matching. This is a compatibility bound, not a proposed source decoder."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import json
from ramsey_sheet_pair_source_control import CODE,ANCHORS,red


def run():
    rows={v:frozenset(i for i,a in enumerate(ANCHORS) if a!=v and red(v,a)) for v in range(1,(ord(CODE[0])-63)+1)}
    T=[q for q in combinations(range(8),3) if all(b-a>=2 for a,b in zip(q,q[1:]))];assert len(T)==20
    out={'graph_anchors':ANCHORS,'literal_triples':len(T),'panels':{}}
    for name,R in [('outside_anchors',{v:s for v,s in rows.items() if v not in ANCHORS}),('all_nonpadding_rows',rows)]:
        # Even allow reusing graph rows for multiple subset matches. Do not count an N as red.
        size=Counter(map(len,R.values()));exact={tuple(sorted(s)) for s in R.values() if len(s)==3};subset={q for s in R.values() for q in combinations(sorted(s),3)};best={k:(-1,None) for k in ('exact','subset')};hist={k:Counter() for k in best}
        for pi in permutations(range(8)):
            image={tuple(sorted(pi[i] for i in q)) for q in T}
            for k,S in [('exact',exact),('subset',subset)]:
                n=len(image&S);hist[k][n]+=1
                if n>best[k][0]:best[k]=(n,[i+1 for i in pi])
        assert all(sum(h.values())==40320 for h in hist.values());out['panels'][name]=dict(nrows=len(R),red_support_sizes=size,best=best,hist=hist,root_column_absent=all(0 not in s for s in R.values()))
    return out
if __name__=='__main__':
    out=run();(Path(__file__).resolve().parents[1]/'results/ramsey_sheet_support_alignment.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
