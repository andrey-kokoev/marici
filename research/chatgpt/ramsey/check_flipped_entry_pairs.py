"""Replay the inherited entry gate, then compare minimum additive repairs.
Repairs are a diagnostic, not part of the entry rule. New rows may repeat."""
from itertools import combinations as K, combinations_with_replacement as KR
from collections import Counter
from check_flag_square_entry import entry_row
from check_six_spoke_row_origins import h

V=set(range(22));S=set(range(5));A=set(range(8));T=A-S
cases=[];minimal=[]
for flip in (False, True):
    g=[s.copy() for s in h]
    if flip:g[2].add(21);g[21].add(2)
    try:entry_row(g,S,A,(4,5),(5,5))
    except ValueError as exc:assert str(exc)=='square contacts leave an obligation uncovered'
    else:raise AssertionError('entry no longer fails')
    def monoch(q,b):return all((j in g[i])==b for i,j in K(q,2))
    needs=[set(q) for q in K(sorted(V),4) if monoch(q,False)]
    F=set()
    for W in (S,T):
        here=[q for q in needs if q&W];units=set().union(*(q&W for q in here if len(q&W)==1));assert all(q&units for q in here);F.update(units);needs=[q for q in needs if not q&W]
    F.update(v for v in V-A if len(g[v]&T)==1 for t in g[v]&T if any(b in g[a] for a in (g[v]&S)-g[t] for b in (g[t]&S)-g[v]))
    miss=[q for q in needs if not q&F];print('flip',flip,'fixed',sorted(F),'misses',len(miss),'example',sorted(miss[0]));rows=[]
    for k in range(23):
        rows=[frozenset(F|set(q)) for q in K(sorted(V-F),k) if all(set(q)&m for m in miss)]
        if rows:break
    print('minimum adds',k,'rows',len(rows),'first repair',sorted(rows[0]-F));cases.append((g,set(rows)))
    repairs=[]
    for k in range(len(V-F)+1):
        for extra in K(sorted(V-F),k):
            X=set(extra)
            if all(X&m for m in miss) and not any(s<=X for s in repairs):repairs.append(X)
    minimal.append({frozenset(F|s) for s in repairs})
common=sorted(cases[0][1]&cases[1][1],key=sorted);print('same rows',len(common));tab=Counter()
for x,y in KR(common,2):
    opts=[]
    for g,_ in cases:
        opts.append(tuple(b for b in (False,True) if not any(all((j in g[i])==b for i,j in K(t,2)) for t in K(sorted(x&y if b else V-(x|y)),3))))
    tab[tuple(opts)]+=1
    if not any(opts):
        for b in (False,True):print('common blocking triple',b,next(t for t in K(sorted(x&y if b else V-(x|y)),3) if all((j in g[i])==b for g,_ in cases for i,j in K(t,2))))
print('allowed mutual links (unflipped,flipped):',tab)
assert minimal[0]==minimal[1];L=sorted(minimal[0],key=sorted);cnt=Counter();example=None
for x,y in K(L,2):
    opts=[]
    for g,_ in cases:
        opts.append(tuple(b for b in (False,True) if not any(all((j in g[i])==b for i,j in K(t,2)) for t in K(sorted(x&y if b else V-(x|y)),3))))
    cnt[tuple(opts)]+=1
    if opts==[(True,),()] and example is None:example=(sorted(x-F),sorted(y-F))
print('minimal rows',len(L),'distinct pair counts',cnt,'example',example)
