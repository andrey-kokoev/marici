"""Two nested roots; input is just C5 from the (3,3) equality case. No circulant matching."""
from itertools import combinations,combinations_with_replacement
from collections import Counter
import networkx as nx

def ind(G,t):return all(not G.has_edge(i,j) for i,j in combinations(t,2))
def valid(G,k):return not any(ind(G,t) for t in combinations(G,k))
cores=[];tot=Counter();types=[]
for a in range(5):
 for b,c in combinations(range(5),2):
    H=nx.cycle_graph(5);H.add_edges_from([(5,6),(5,7),(6,a),(7,b),(7,c)])
    if H.has_edge(b,c) or not valid(H,4):continue
    if any(nx.is_isomorphic(H,J) for J in cores):continue
    cores.append(H)
for j,H in enumerate(cores):
 triples=[t for t in combinations(H,3) if ind(H,t)];degrees={i:4-H.degree(i) for i in H}; balanced=legal=0
 for L in combinations_with_replacement(triples,4):
    if Counter(i for t in L for i in t)!=degrees:continue
    balanced+=1;G=H.copy();G.add_edges_from((12,i) for i in range(8,12));G.add_edges_from((8+i,v) for i,t in enumerate(L) for v in t)
    if not valid(G,5):continue
    assert max(nx.triangles(G).values())==0;legal+=1;nx.set_node_attributes(G,{i:i==12 for i in G},'root');match=lambda x,y:x['root']==y['root']
    if not any(nx.is_isomorphic(G,J,node_match=match) for J in types):types.append(G)
 print('H',j,'triples/balanced/legal',len(triples),balanced,legal,'edges',sorted(H.edges()))
print('rooted isomorphism classes',len(types))
