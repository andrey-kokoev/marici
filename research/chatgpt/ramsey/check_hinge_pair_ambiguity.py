"""Midpoint: certificate of two legal extensions, not a solver stall.
Use the full result only as one witness; it is never input to the reader.
Check a single-pair change by inspecting its opposite-sign common neighbors.
"""
from itertools import combinations
from check_cut_germs import read,complete


def pair(x,y):return tuple(sorted((x,y)))

def audit():
    xs,raw=read(0); peak=complete(raw,len(xs)); ids={x:i for i,x in enumerate(xs)}
    assert all(c in (1,2) for c in peak.values())
    assert all(len({peak[e] for e in combinations(f,2)})==2 for f in combinations(range(len(xs)),4))
    for n in (1,2,3):
        for hs in combinations(range(4),n):
            live,t=read(0,hinges=hs); V=set(range(len(live)))
            ext={e:peak[pair(*(ids[live[j]] for j in e))] for e in t}
            assert all(v in (0,ext[e]) for e,v in t.items())
            free=[]
            for (a,b),c in ext.items():
                if t[a,b]:continue
                common={z for z in V-{a,b} if ext[pair(a,z)]==ext[pair(b,z)]==3-c}
                if all(ext[pair(i,j)]==c for i,j in combinations(common,2)):
                    free.append((a,b,common))
            assert free
            if n==3:
                a,b,C=min(free,key=lambda f:len(f[2]))
                coord=lambda i:tuple(x for x,_ in live[i])  # doubled chart
                print('omitted',({0,1,2,3}-set(hs)).pop(),'free',len(free),
                      'example',coord(a),coord(b),'common',[coord(i) for i in sorted(C)])

if __name__=='__main__':audit()
