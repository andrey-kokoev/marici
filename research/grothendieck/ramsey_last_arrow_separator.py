"""An isolate-shift test for last-arrow separation. Operate on formal shape
sums and on order counts, not population coordinates divided by automorphisms.
No joint destination basis is used to construct the test.
"""
from collections import Counter
from functools import lru_cache
from fractions import Fraction
from math import factorial
from pathlib import Path
import json
from ramsey_reachable_word_basis import code,grade,order_counts_cached,candidates,reduce_rows
from ramsey_child_centered_layer import delete
from ramsey_mark_closure_rank import rank


@lru_cache(None)
def deck(g,f):
    return Counter(code(delete(g,i)) for i in range(len(g)) if grade(g)-grade(delete(g,i))==f)


def lower(row,f):
    out=Counter()
    for g,c in row.items():
        for h,w in deck(g,f).items():out[h]+=c*w
    return {g:c for g,c in out.items() if c}


@lru_cache(None)
def isolate_test(g):
    terms={g:1};out=Counter();k=0
    while terms:
        for h,w in terms.items():out[code(h+(0,)*k)]+=Fraction((-1)**k*w,factorial(k))
        terms=lower(terms,1);k+=1
    out={h:w for h,w in out.items() if w}
    assert not lower(out,1)
    return out


def check(n,a,gs):
    words=candidates(n,a);s=[u for u in words if u[-1]=='S'];i=[u for u in words if u[-1]=='I'];orig={u:[order_counts_cached(g).get(u,0) for g in gs] for u in words};test={u:[] for u in s};nonzero=0
    for j,g in enumerate(gs):
        q=isolate_test(g);h=Counter()
        for p,w in lower(q,0).items():
            for u,v in order_counts_cached(p).items():h[u+'S']+=w*v
        if any(h.values()):nonzero+=1
        for u in s:test[u].append(h[u])
    rs=len(reduce_rows({u:orig[u] for u in s})[0]);ri=len(reduce_rows({u:orig[u] for u in i})[0]);rt=len(reduce_rows(test)[0])
    # Conservative: when test rank falls short, check actual intersection separately.
    joint=rs+ri if rt==rs else len(reduce_rows(orig)[0]);return rs,ri,rt,rs+ri-joint,nonzero


def main():
    data=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());levels={n:list(map(tuple,data[tag+'_adjacency'])) for n,tag in ((8,'parent'),(9,'child'))}
    for n in range(7,0,-1):levels[n]=sorted({code(delete(g,v)) for g in levels[n+1] for v in range(n+1)})
    for n,level in sorted(levels.items()):
        report={a:check(n,a,[g for g in level if grade(g)==a]) for a in sorted(set(map(grade,level)))}
        misses=[(a,t[:4]) for a,t in report.items() if t[0]!=t[2]];mixed=[(a,t[3]) for a,t in report.items() if t[3]]
        print(n,'slices',len(report),'test shortfalls',misses,'mixed dimensions',mixed,flush=True)
        for a,t in report.items():
            if (n,a) in ((8,4),(9,4),(9,5)):
                print(n,a,'stay/increase/test/intersection/nonzero probe count',t,flush=True)
                gs=[g for g in level if grade(g)==a];rs=rank([deck(g,0) for g in gs]);rp=rank([lower(isolate_test(g),0) for g in gs]);ri=rank([deck(g,1) for g in gs]);joint=rank([{(e,p):w for e in (0,1) for p,w in deck(g,e).items()} for g in gs]);assert rs-rp==rs+ri-joint
                print('unrestricted order-weight responses: stay, test, increase, joint, intersection',rs,rp,ri,joint,rs+ri-joint,flush=True)

if __name__=='__main__':main()
