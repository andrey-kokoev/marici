"""Fix the outer row with 13 first. Enumerate individual common seats
(including their contact to the outer row); the new--new common links are
all second. Analyze which seats can coexist, allowing repeated rows."""
from collections import Counter
from itertools import combinations as K,combinations_with_replacement as KR
from check_finish_seat_necessity import parent
from check_parent_miss_capacity import solve_n

def rows(g,first,second):
    s,v,N=solve_n(g,1);x=N[0];cs=[]
    with s:
        while s.solve(assumptions=[v[i,x] for i in first]+[-v[i,x] for i in second]):
            m=s.get_model();r={i for i in range(x) if v[i,x] in m};cs.append(r);s.add_clause([-u for u in m])
    return cs

def add(g,r):return [z|({len(g)} if i in r else set()) for i,z in enumerate(g)]+[r]

def analyze():
    g=parent((4,4));X=rows(g,[13,18],[19]);print('outer rows with 13',len(X));stats=Counter();examples={};allpairs=[]
    separators=set(range(21));tagpairs=Counter();sizes=[];bip=[]
    for r in X:
        H=add(g,r);V=set(range(21));C=rows(H,[18,19],[]);B=[V-z for z in C];pairs={};tri=[]
        for i,j in KR(range(len(C)),2):
            common=B[i]&B[j];
            if not any(all(v not in H[u] for u,v in K(t,2)) for t in K(common,3)):pairs[i,j]=common
        sizes.append((len(C),len(pairs)));adj={}
        for i,j in pairs:
            separators &= C[i]^C[j];adj.setdefault(i,set()).add(j);adj.setdefault(j,set()).add(i)
            tagpairs[tuple(sorted(tuple(v for v in (12,14) if v in C[w]) for w in (i,j)))]+=1
        colors={};ok=True
        for i in adj:
            if i in colors:continue
            colors[i]=0;stack=[i]
            while stack:
                w=stack.pop()
                for v in adj[w]:
                    if v not in colors:colors[v]=1-colors[w];stack.append(v)
                    elif colors[v]==colors[w]:ok=False
        bip.append(ok)
        for (i,j),q in pairs.items():
            for k in range(j,len(C)):
                if (i,k) not in pairs or (j,k) not in pairs:continue
                miss=q&B[k];block=[(u,v) for u,v in K(sorted(miss),2) if v not in H[u]];assert block;tri.append(block)
        key=(bool(C),bool(pairs),bool(tri));stats[key]+=1;examples.setdefault(key,(sorted(r),len(C),len(pairs),len(tri)));allpairs.extend(tri)
    assert separators=={9} and all(bip) and not allpairs
    s,v,N=solve_n(g,2)
    with s:
        print('without X: pair same at 9 (both second, both first)',[s.solve(assumptions=[v[i,x] for x in N for i in (18,19)]+[(1 if b else -1)*v[9,x] for x in N]) for b in (False,True)])
    print('separating old vertices',separators,'tag pair patterns',tagpairs,'bipartite',sum(bip),'sizes',sizes)
    print('categories: (single, pair, pairwise compatible triple)',stats,examples);print('triple count',len(allpairs),'most frequent blockers',Counter(e for block in allpairs for e in block).most_common(12))
if __name__=='__main__':analyze()
