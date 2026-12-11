"""Generate measured-word span certificates, not destination-mark measurements.
A is the sum of the two arrows (any legal extension). For I^r A^k, k=0,1,2,
the count is a power sum in r. Compute its coefficients from the old graph.
"""
from collections import Counter,defaultdict
from itertools import combinations_with_replacement
from functools import lru_cache
import argparse
from pathlib import Path
import json
from ramsey_gain_antichain import independent,extend
from ramsey_child_centered_layer import canon


def powers(g,kmax):
    L=independent(g);a=max(map(int.bit_count,L));M=[t for t in L if t.bit_count()==a];C=Counter()
    for m in M:
        d=Counter({m:1})
        for u,w in C.items():d[u|m]-=w
        C.update(d);C=Counter({u:w for u,w in C.items() if w})
    full=(1<<len(g))-1
    free=[0]*(full+1)
    for s in L:free[s]=1
    for i in range(len(g)):
        for s in range(full+1):
            if s>>i&1:free[s]+=free[s^(1<<i)]
    ans=[Counter() for k in range(kmax+1)]
    for u,w in C.items():
        f=full^u;j=free[f];ans[0][j]+=w
        if kmax==0:continue
        proj=Counter(t&f for t in L)
        for t,n in proj.items():ans[1][j+free[f^t]]+=w*n
        if kmax<2:continue
        for t,v in combinations_with_replacement(proj,2):
            ans[2][j+free[f^t]+free[f^v]+free[f^(t|v)]]+=w*proj[t]*proj[v]*(1 if t==v else 2)
        # Positive pair between the last two labels: their old supports must
        # be disjoint. An early label cannot be adjacent to both late labels.
        for t in L:
            for v in L:
                if not t&v:ans[2][j+free[f&~t]+free[f&~v]]+=w
    return ans


PRIME=1009
class Basis:
    def __init__(self):self.piv={};self.selected=[];self.piv_order=[];self.diag=1
    def add(self,vec,tag):
        v=[x%PRIME for x in vec]
        for i in range(len(v)):
            if not v[i]:continue
            if i not in self.piv:
                self.diag=self.diag*v[i]%PRIME;self.piv_order.append(i)
                z=pow(v[i],-1,PRIME);self.piv[i]=[x*z%PRIME for x in v];self.selected.append(tag);return True
            b=self.piv[i];z=v[i];v[i:]=[(x-z*y)%PRIME for x,y in zip(v[i:],b[i:])]
        return False


def direct_tail_checks():
    # Independent explicit words on all four-label triangle-free shapes.
    from ramsey_parent_kernel_probe import rows
    @lru_cache(None)
    def visit(g,r,k):
        if r+k==0:return 1
        return sum(visit(extend(g,s),max(0,r-1),k-int(not r)) for s,b in rows(g)[1] if not r or b)
    levels=[()]
    for _ in range(4):levels=sorted({canon(extend(g,s))[0] for g in levels for s in independent(g)})
    for g in levels:
        cs=powers(g,2)
        for r in range(3):
            for k in range(3):assert sum(w*d**r for d,w in cs[k].items())==visit(g,r,k)
    print('direct tail checks',len(levels)*9)


def main(export=None):
    layer=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());G=layer['parent_adjacency'];a=layer['parent_grade'];b=layer['child_grade'];ids=[i for i in range(len(G)) if a[i]==4];lookup={i:k for k,i in enumerate(ids)};K=defaultdict(list)
    for i,j,w in layer['entries_parent_child_weight']:
        if i in lookup:K[j].append((lookup[i],w))
    columns=defaultdict(lambda:[0]*len(ids))
    for i in ids:
        for k,c in enumerate(powers(G[i],2)):
            for d,w in c.items():columns['',k,d][lookup[i]]+=w
    for j,row in K.items():
        p='S' if b[j]==4 else 'I'
        for k,c in enumerate(powers(layer['child_adjacency'][j],2 if p=='S' else 1)):
            for d,z in c.items():
                if z:
                    col=columns[p,k,d]
                    for i,w in row:col[i]+=w*z
    basis=Basis()
    for p,k in [('',0),('',1),('S',0),('S',1),('',2),('S',2)]:
        for tag,v in sorted(columns.items()):
            if tag[:2]==(p,k):basis.add(v,tag)
        print('through',p,k,'coefficient rank mod',PRIME,len(basis.piv),flush=True)
    # Prefix two arrows. Group child weights first, then use the same symbolic
    # tail formula once on each ten-label destination. Start with stays only.
    for prefix in ('SS',):
        pop=defaultdict(Counter)
        for j,row in K.items():
            if ('S' if b[j]==4 else 'I')!=prefix[0]:continue
            g=layer['child_adjacency'][j];L=independent(g);M=[s for s in L if s.bit_count()==b[j]]
            for s in L:
                if any(not t&s for t in M):continue
                dest=canon(extend(g,s))[0];h=pop[dest]
                for i,w in row:h[i]+=w
        for g,h in pop.items():
            for k,c in enumerate(powers(g,0)):
                for d,z in c.items():
                    if z:
                        v=columns[prefix,k,d]
                        for i,w in h.items():v[i]+=w*z
        for k in range(1):
            for tag,v in sorted(columns.items()):
                if tag[:2]==(prefix,k):basis.add(v,tag)
            print('through',prefix,k,'coefficient rank mod',PRIME,len(basis.piv),flush=True)
        if len(basis.piv)==len(ids):break
    # Exhibit actual word sums, not merely coefficient measurements. Their
    # modular values equal the integer word counts reduced modulo PRIME.
    families=sorted({tag[:2] for tag in columns if tag[0]!='I'});observed=Basis()
    for depth in range(160):
        for p,k in families:
            r=depth-len(p)-k
            if r<0:continue
            vec=[0]*len(ids)
            for (u,l,d),v in columns.items():
                if (u,l)!=(p,k):continue
                m=pow(d,r,PRIME)
                for i,z in enumerate(v):vec[i]+=z*m
            observed.add(vec,(p,r,k))
        if len(observed.piv)==len(ids):break
    assert len(observed.piv)==len(ids)==176
    order=observed.piv_order;inversions=sum(x>y for i,x in enumerate(order) for y in order[i+1:]);det=observed.diag*(-1)**inversions%PRIME
    print('word-sum basis size, maximum depth used, determinant modulo',PRIME,':',len(order),depth,det)
    cert=dict(parent_indices=ids,rows_prefix_r_any_suffix=observed.selected,modulus=PRIME,determinant=det,max_depth=depth)
    if export:Path(export).write_text(json.dumps(cert,indent=1),encoding='utf8')
    return cert

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--export');args=parser.parse_args();direct_tail_checks();main(args.export)
