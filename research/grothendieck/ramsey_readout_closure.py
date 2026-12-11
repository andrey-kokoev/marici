"""Test closure of complete lower-order data plus critical value/normal readouts
on reachable populations. Coordinates use exact labeled multiplicities.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import comb,gcd,lcm
from itertools import combinations
import json
from pathlib import Path
from ramsey_reachable_word_basis import (code,delete,grade,order_counts_cached,aut,reduce_rows,independent)
from ramsey_four_stay_critical import density_word
from ramsey_three_stay_replacement_readout import weight
from ramsey_four_stay_split_jets import trace

@lru_cache(None)
def feature(w):
    r=w.count('S');d=len(w)-r;f=Counter()
    if w.endswith('I'):f['past:'+w]=1 # equivalent to all lower homogeneous parts; see proof
    K=density_word(w,True)
    if r==4:
        for (s,j),v in trace(K).items():f['line:%s:%s'%(s,j)]+=v
        six={(3,0,0):-9,(2,1,0):2,(1,2,0):3,(2,0,1):-5}
        for (a,b,c,e),v in K.items():
            if (a,b,c)==(1,1,0):f['five-prefix']+=v
            if (a,b,c) in six:f['six-prefix']+=v*six[a,b,c]
            if d-e>=4:f['J:'+str(d-e)]+=v*weight(a,b,c)
    elif r==3:
        for (a,b,c),v in K.items():
            for i,j,t in ((0,a,1),(1,a+b,1),(2,a,c-b),(3,a+b,b-a)):f['line:%s:%s'%(i,j)]+=t*v
            if d>=4:f['W']+=v*weight(a,b,c)
    return {k:v for k,v in f.items() if v}

def nd(g):
    S=independent(g);a=max(s.bit_count() for s in S);ms=[s for s in S if s.bit_count()==a];inc=sum(any(not (u&m) for m in ms) for u in S);return inc,len(S)-inc

class Slice:
    def __init__(self,G,wordset=None):
        self.G=G;n=len(G[0]);r=n-grade(G[0]);assert r in (3,4)
        fs=[order_counts_cached(g) for g in G];ws=sorted(set().union(*fs));R={w:[z.get(w,0)//aut(g) for g,z in zip(G,fs)] for w in ws};self.R=R
        assert all(len(g)==n and grade(g)==n-r for g in G)
        assert all(all(v%aut(g)==0 for v in z.values()) for g,z in zip(G,fs))
        self.basis=reduce_rows(R)[0] if wordset is None else wordset;basis=self.basis
        rows={w:Counter() for w in basis};self.rows=rows
        counts=[nd(g) for g in G];self.arrows={e:[] for e in ('I','S')}
        for w in basis:
            vals=R[w];row=rows[w];row['mass']=sum(vals)
            for v in ws:
                H=sum(a*z.get(v,0) for a,z in zip(vals,fs) if a)
                if H:
                    for k,b in feature(v).items():row[k]+=H*b
            for i,e in enumerate(('I','S')):self.arrows[e].append(sum(a*t[i] for a,t in zip(vals,counts)))
        self.state={k:[s.get(k,0) for s in rows.values()] for k in sorted(set().union(*rows.values()))}

# Row elimination on feature vectors in history-coefficient coordinates.
def echelon(rows):
    p={};names=[]
    for k,r in rows.items():
        v=list(map(F,r))
        for j,w in sorted(p.items()):
            if (b:=v[j]):v=[a-b*t for a,t in zip(v,w)]
        j=next((i for i,a in enumerate(v) if a),None)
        if j is not None:p[j]=[a/v[j] for a in v];names.append(k)
    return p,names

def kernel(rows):
    p,_=echelon(rows);n=len(next(iter(rows.values())));out=[]
    for k in range(n):
        if k in p:continue
        v=[F(int(i==k)) for i in range(n)]
        for j,z in sorted(p.items(),reverse=True):v[j]=-sum(a*b for a,b in zip(z[j+1:],v[j+1:]))
        den=lcm(*(a.denominator for a in v));v=[int(a*den) for a in v];g=gcd(*v);out.append([a//g for a in v])
    return out

def layers():
    D=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());G={9:list(map(tuple,D['child_adjacency'])),8:list(map(tuple,D['parent_adjacency']))}
    for n in (7,6,5):G[n]=sorted({code(delete(g,i)) for g in G[n+1] for i in range(n+1)})
    return G

def dot(v,w):return sum(a*b for a,b in zip(v,w))

def c4(g):
    return sum(comb((g[i]&g[j]).bit_count(),2) for i,j in combinations(range(len(g)),2))//2

def augmented(s):
    mark=list(map(c4,s.G));return s.state|{'C4':[dot(s.R[w],mark) for w in s.basis]}

def motif_diff(s,v):
    pop=[dot(v,col) for col in zip(*(s.R[w] for w in s.basis))];out=Counter()
    for g,z in zip(s.G,pop):
        for k in (2,3,4):
            for vs in combinations(range(len(g)),k):
                mask=sum(1<<i for i in vs);out[tuple(sorted((mask&g[i]).bit_count() for i in vs))]+=z
    return {k:x for k,x in out.items() if x}

def witness(s,e,v):
    assert all(not dot(v,row) for row in s.state.values());lo=[max(-x,0) for x in v];hi=[max(x,0) for x in v]
    m=dot(hi,s.state['mass']);assert m==dot(lo,s.state['mass'])>0
    out=[dot(z,s.arrows[e]) for z in (hi,lo)];assert out[0]!=out[1]
    return dict(history_coefficients={w:str(x) for w,x in zip(s.basis,v) if x},parent_mass_each=str(m),positive_child_mass=str(out[0]),negative_child_mass=str(out[1]),child_mass_difference=str(out[0]-out[1]),C4_difference=str(dot(v,augmented(s)['C4'])))

def local_update(parent,child):
    # Choose an independent chart, then compute the exact map on that chart.
    _,names=echelon(parent);n=len(names);assert n==len(next(iter(parent.values())))
    H=[list(map(F,parent[k]))+[F(i==j) for j in range(n)] for i,k in enumerate(names)]
    for j in range(n):
        i=next(i for i in range(j,n) if H[i][j]);H[i],H[j]=H[j],H[i];H[j]=[x/H[j][j] for x in H[j]]
        for i in range(n):
            if i!=j and (x:=H[i][j]):H[i]=[v-x*w for v,w in zip(H[i],H[j])]
    inverse=list(zip(*(r[n:] for r in H)));A={k:[dot(b,col) for col in inverse] for k,b in child.items()};cols=list(zip(*(parent[k] for k in names)))
    assert all([dot(a,col) for col in cols]==child[k] for k,a in A.items());return names,A

def transition_check(G,s,ch,e):
    D=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());at={g:i for i,g in enumerate(s.G)};to={g:i for i,g in enumerate(ch.G)};links=[(at[G[8][i]],to[G[9][j]],w) for i,j,w in D['entries_parent_child_weight'] if G[8][i] in at and G[9][j] in to]
    for w in s.basis:
        child=[0]*len(ch.G)
        for i,j,m in links:child[j]+=s.R[w][i]*m
        assert child==ch.R[w+e]
    assert s.arrows[e]==ch.state['mass']

EXPECTED={(5,3):(1,1),(6,3):(6,6),(7,3):(15,15),(7,4):(4,4),(8,3):(29,28),(8,4):(19,18),(9,3):(49,46),(9,4):(48,39)}

def main(export=False):
    G=layers();cert={}
    for n,gs in sorted(G.items()):
        for r,e in ((3,'S'),(4,'I')):
            ss=[g for g in gs if grade(g)==n-r]
            if not ss:continue
            s=Slice(ss);K=kernel(s.state);rank=len(s.basis)-len(K);assert (len(s.basis),rank)==EXPECTED[n,r];print(n,r,'reachable / state',len(s.basis),rank)
            if n<8:continue
            m=s.arrows[e];aug=augmented(s);KA=kernel(aug);assert any(dot(v,m) for v in K)
            # Storing exact previous incoming-branch basis coefficients is a
            # different state from storing all lower-degree population moments.
            branch=s.state|{('branch',w):[int(w==z) for z in s.basis] for w in s.basis if w.endswith('I')};assert not kernel(branch)
            if n==8:
                assert len(K)==1 and not KA;v=K[0];z=witness(s,e,v);mo=motif_diff(s,v);assert mo[2,2,2,2]==int(z['C4_difference'])
                if r==3:
                    u=mo[2,2,2,2];assert mo=={(1,1,1,1):u,(2,2,2,2):u,(1,1,2,2):-2*u};assert dot(v,s.arrows['I'])==-dot(v,s.arrows['S'])
                    pop=[dot(v,col) for col in zip(*(s.R[w] for w in s.basis))];ip=Counter()
                    for g,x in zip(s.G,pop):
                        for t in independent(g):ip[t.bit_count()]+=x
                    assert not any(ip.values())
                ch=Slice([g for g in G[9] if grade(g)==5],[w+e for w in s.basis]);transition_check(G,s,ch,e);names,A=local_update(aug,augmented(ch));z['parent_chart']=names
                print(e,'child mass distinguishes; C4 repair, verified child rows:',len(A));cert[f'{n}:{r}:{e}']=z
            else:
                neq=next(v for v in KA if dot(v,m));assert len(s.basis)-len(KA)=={3:47,4:40}[r];assert not dot(neq,aug['C4']);cert[f'{n}:{r}:{e}:C4']=witness(s,e,neq);print(e,'C4 repaired rank',len(s.basis)-len(KA),'still loses next mass')
    dest=Path(__file__).with_name('ramsey_readout_closure_witnesses.json')
    if export:dest.write_text(json.dumps(cert,indent=2)+'\n',encoding='utf8')
    else:assert cert==json.loads(dest.read_text())

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--export',action='store_true');main(ap.parse_args().export)
