"""Independent complete-matching comparator, not a decoder from Excel cells. Regenerate the finite family rather than infer admissibility from terminal replies."""
from pathlib import Path
import sys,json
from itertools import combinations
from collections import Counter
D=Path(__file__).resolve().parents[1]/'results';sys.path.insert(0,str(D.parents[1]/'chatgpt'/'ramsey'))
from ramsey_row_quotient_constructor import frame_records,R,move,flags,action

def good(m):return m<=flags and len(m)==15==len(dict(m))==len({j for i,j in m})
def cycle(m,rm):
    f=dict(m);g={j:i for i,j in rm};u=0;w=[]
    while u not in w:w.extend([u,f[u]]);u=g[f[u]]
    assert u==0 and len(w)==len(set(w));return tuple(w)
def run():
    E=list(combinations(range(4),2));y=[3,2,1,0];Y=action(tuple(E.index(tuple(sorted((y[i],y[j])))) for i,j in E));p=(0,16);q=next(iter(move({p},Y)));assert q==(14,21);marks={p,(7,29)};cases=[]
    for F,H,ms in frame_records:
        for m in ms:
            if not marks<=m:continue
            assert good(m);r=move(m,R);cases.append((F,cycle(m,r),m));assert (q not in m or not good(m-{q}))
    out=[]
    for F,w,m in cases:
        if q not in m:continue
        for K,v,h in cases:
            if F!=K or w!=v or q in h:continue
            old=m-h;new=h-m;verts={x for edge in old|new for x in edge};assert old and len(old)==len(new) and not verts&set(w);assert all(len([e for e in old if x in e])==len([e for e in new if x in e])==1 for x in verts);assert good((m-old)|new) and (m-old)|new==h
            out.append(dict(entry_cycle=w,remove=sorted(old),add=sorted(new),missing_endpoints_after_single_deletion=q,first_retained=(p in m and p in h),unchanged_entry_edges=[(i,dict(h)[i]) for i in w[::2]]))
    assert out;receipt=dict(first=p,companion=q,admitted_with_marks=len(cases),with_companion=sum(q in m for _,_,m in cases),without=sum(q not in m for _,_,m in cases),same_frame_and_entry_cycle=out,min_changes_omitting_companion=min(len(t['remove'])+len(t['add']) for t in out));(D/'ramsey_hall_companion_intervention.json').write_text(json.dumps(receipt,indent=1)+'\n');print(receipt)
if __name__=='__main__':run()
