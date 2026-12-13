"""Run with uv run --with networkx --with python-sat python check_competition_22.py."""
from collections import Counter
from itertools import combinations
from functools import reduce
from operator import and_, or_
import networkx as nx
from check_signature_22 import Inventory
from check_catalogue_bound import cliques


def audit():
    inv = Inventory()
    conflicts = inv.conflicts()
    exceptional = sorted({a for a,x,y in conflicts})
    for a in exceptional:
        g = nx.Graph()
        g.add_nodes_from(inv.groups[a,])
        g.add_edges_from((x,y) for i,x,y in conflicts if i==a)
        colors = Counter()
        for x,y in g.edges:
            colors[''.join(c for c,s,t in zip('NY',inv.masks[x],inv.masks[y]) if not s&t)] += 1
        print(a, 'edges', colors, 'isolates', nx.number_of_isolates(g))
        for component in nx.connected_components(g):
            if len(component)==1:
                continue
            h = g.subgraph(component)
            print('component',len(h),h.size(),'distinct neighborhoods',len({frozenset(h[x]) for x in h}))
            left,right = nx.bipartite.sets(h)
            assert len(left)*len(right)==h.size()
            c = int(a!=31)
            # Every cross pair lacks a common triangle of the permitted color.
            def masks(group, color, op):
                return reduce(op,(inv.masks[x][color] for x in group))
            assert not masks(left,c,or_) & masks(right,c,or_)
            for group,color in [(component,1-c),(left,c),(right,c)]:
                common = masks(group,color,and_)
                assert common
                t = inv.p.triangles[color][(common & -common).bit_length()-1]
                print('shared triangle',len(group),'NY'[color],tuple(v for j,v in enumerate(inv.p.old) if t>>j&1))
            match = nx.bipartite.maximum_matching(h,top_nodes=left)
            cover = nx.bipartite.to_vertex_cover(h,match,top_nodes=left)
            assert len(cover)*2==len(match) and all(x in cover or y in cover for x,y in h.edges)
            print('sides',len(left),len(right),'minimum cover',sorted(cover))
    counts = Counter()
    for a,b in combinations(sorted(inv.host),2):
        A,B,D = inv.groups[a,], inv.groups[b,], inv.groups.get((a,b),[])
        xs = A+B+D
        graph = [sum(1<<j for j,y in enumerate(xs) if inv.pair(x,y)) for x in xs]
        for q in cliques(graph,(1<<len(xs))-1,3):
            if sum(i<len(A) for i in q)<=1 and sum(len(A)<=i<len(A)+len(B) for i in q)<=1:
                counts[a,b]+=1
    print(counts, 'total',sum(counts.values()))
    print('exceptional overlap',sum(n for k,n in counts.items() if set(k).intersection(exceptional)))
    for size in range(1,21):
        covers = [s for s in combinations(sorted(inv.host),size) if all(set(k).intersection(s) for k in counts)]
        if covers:
            print('minimum site covers',covers)
            break


if __name__=='__main__':
    audit()
