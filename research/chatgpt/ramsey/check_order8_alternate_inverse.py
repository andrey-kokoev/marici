"""Try one deletion rule on every legal extension. No degree-two test on X."""
from itertools import combinations
from ramsey_forward_constructor import forward_stages


def audit():
    ref=list(forward_stages(3,4,2))[-1];V=set(range(7));g={i:ref[i]&V for i in V}
    a,h=0,1;o,=[i for i in range(6) if not (g[i]&set(range(6)))];old,=g[o];b,=g[old]-{o,a};c,=(g[a]&g[b])-{old}
    legal=[]
    for mask in range(128):
        r={i for i in V if mask>>i&1}
        if any(j in g[i] for i,j in combinations(r,2)):continue
        if any(all(j not in g[i] for i,j in combinations(t,2)) for t in combinations(V-r,3)):continue
        G={**{i:(v|{7} if i in r else v.copy()) for i,v in g.items()},7:r}
        x,=G[o]-G[a];before={i:v-{x} for i,v in G.items() if i!=x};assert before==g
        prev,=before[o];other,=before[prev]-{o,a};centre,=(before[a]&before[other])-{prev}
        assert (other,centre)==(b,c);legal.append(r)
    least=set.intersection(*legal);assert least in legal
    print('recovered predecessor and comparisons for:',[sorted(r) for r in legal],'; least row:',sorted(least))

if __name__=='__main__':audit()
