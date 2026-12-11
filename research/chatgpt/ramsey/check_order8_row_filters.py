"""Filter all 128 rows. Separate the deletion clause from comparison recovery."""
from itertools import combinations
from ramsey_forward_constructor import forward_stages
from check_centre_tag_inverse import read_eight


def audit():
    ref=list(forward_stages(3,4,2))[-1]; V=set(range(7));g={i:ref[i]&V for i in V};mark=0,1
    o,=[i for i in range(6) if not (g[i]&set(range(6)))];prev,=g[o];a=mark[0];b,=g[prev]-{a,o};c,=(g[a]&g[b])-{prev}
    stages=[[],[],[]]
    for mask in range(128):
        r={i for i in V if mask>>i&1};h={**{i:(v|{7} if i in r else v.copy()) for i,v in g.items()},7:r}
        if any(all(j in h[i] for i,j in combinations(t,2)) for t in combinations(h,3)):continue
        if any(all(j not in h[i] for i,j in combinations(t,2)) for t in combinations(h,4)):continue
        stages[0].append(sorted(r));cand=[i for i in h[o] if len(h[i])==2]
        if cand!=[7]:continue
        assert {i:v-{7} for i,v in h.items() if i!=7}==g
        stages[1].append(sorted(r))
        try: x,ends,centre=read_eight(h,mark,o)
        except ValueError:continue
        if (ends,centre)==((a,b),c):stages[2].append(sorted(r))
    for name,rs in zip(('legal','reverse','comparisons'),stages):print(name,len(rs),rs)
    assert stages[2]==[sorted(ref[7])]

if __name__=='__main__':audit()
