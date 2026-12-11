"""Predict the separated 8 x 44 kernel from cover predicates. No support catalogue
or named-row loop in symbolic(). Reference expansion is separate and checks each entry.
"""
from collections import Counter
from functools import lru_cache,reduce
from itertools import combinations,permutations
from ramsey_mixed_live_grade import parents,trim,compile_state

class Algebra:
    # Reduced ordered Boolean diagrams on old label incidences. 0 and 1 are constants.
    def __init__(self,n):self.n=n;self.nodes=[(n,0,0),(n,1,1)];self.uniq={}
    def node(self,i,l,h):
        if l==h:return l
        k=i,l,h
        if k not in self.uniq:self.uniq[k]=len(self.nodes);self.nodes.append(k)
        return self.uniq[k]
    @lru_cache(None)
    def conj(self,x,y):
        if min(x,y)==0:return 0
        if x==1 or x==y:return y
        if y==1:return x
        i,a,b=self.nodes[x];j,c,d=self.nodes[y];z=min(i,j)
        return self.node(z,self.conj(a if i==z else x,c if j==z else y),self.conj(b if i==z else x,d if j==z else y))
    @lru_cache(None)
    def neg(self,x):
        if x<2:return 1-x
        i,l,h=self.nodes[x];return self.node(i,self.neg(l),self.neg(h))
    @lru_cache(None)
    def count(self,x,start=0):
        if x<2:return x<<(self.n-start)
        i,l,h=self.nodes[x];return (self.count(l,i+1)+self.count(h,i+1))<<(i-start)
    @lru_cache(None)
    def move(self,x,p):
        if x<2:return x
        i,l,h=self.nodes[x];v=self.node(p[i],0,1);a=self.conj(self.neg(v),self.move(l,p));b=self.conj(v,self.move(h,p));return self.neg(self.conj(self.neg(a),self.neg(b)))
    def eval(self,x,s):
        while x>=2:
            i,l,h=self.nodes[x];x=h if s>>i&1 else l
        return x

def symbolic(g):
    n=len(g);B=Algebra(n);AND=B.conj;NOT=B.neg;bits=[B.node(i,0,1) for i in range(n)];a=4;o=(0,2,1,3)
    def miss(X):return reduce(AND,(NOT(bits[i]) for i in X),1)
    def negsets(k):return [X for X in combinations(range(n),k) if all(not(g[i]>>j&1) for i,j in combinations(X,2))]
    E=[(i,j) for i,j in combinations(range(n),2) if g[i]>>j&1];D=reduce(AND,(NOT(AND(bits[i],bits[j])) for i,j in E),1)
    for X in negsets(a):D=AND(D,NOT(miss(X)))
    clauses=[]
    def add(J,b):clauses.append(tuple(AND(D,b) if i in J else D for i in o))
    for j in (2,3,4):
        for J in combinations(range(4),j):
            if 0 in J and 1 in J:continue
            for X in negsets(a+1-j):add(J,miss(X))
    for b in bits:add((0,1),b)
    def clean(dom,boxes):
        while all(dom):
            keep=set();new=list(dom)
            for box in boxes:
                eff=tuple(map(AND,dom,box))
                if not all(eff):continue
                live=[i for i,(x,y) in enumerate(zip(eff,dom)) if x!=y]
                if not live:return None
                if len(live)==1:
                    i=live[0];new[i]=AND(new[i],NOT(eff[i]))
                else:keep.add(eff)
            if tuple(new)!=dom:dom=tuple(new);boxes=keep;continue
            return dom,tuple(sorted(b for b in keep if not any(b!=c and all(AND(x,y)==x for x,y in zip(b,c)) for c in keep)))
        return None
    P=[p for p in permutations(range(n)) if all((g[i]>>j&1)==(g[p[i]]>>p[j]&1) for i,j in combinations(range(n),2))]
    def rep(st):
        d,bs=st;return min((tuple(B.move(x,p) for x in d),tuple(sorted(tuple(B.move(x,p) for x in b) for b in bs))) for p in P)
    start=rep(clean((D,)*4,clauses));tabs=[];layer={start:1};atomstats=[]
    for depth in range(len(o)):
        nxt=Counter();tab={};stats=Counter()
        for st,w in layer.items():
            dom,bs=st;atoms=[(dom[0],())]
            for x in sorted({b[0] for b in bs}):
                atoms=[(v,f+(x,) if yes else f) for z,f in atoms for yes,v in [(0,AND(z,NOT(x))),(1,AND(z,x))] if v]
            T=Counter()
            for z,hit in atoms:
                t=clean(dom[1:],[b[1:] for b in bs if b[0] in hit]);k=B.count(z);stats[k]+=1
                if t is not None:T[rep(t)]+=k
            tab[st]=T
            for t,k in T.items():nxt[t]+=w*k
        tabs.append(tab);atomstats.append(stats);layer=nxt
    return B,P,tabs,layer,atomstats


def check(g,B,P,tabs):
    I,raw=compile_state(g,(2,1,0,0));A=(1<<len(I))-1;o=(0,2,1,3)
    acts=[tuple(I.index(sum(1<<p[i] for i in range(len(g)) if s>>i&1)) for s in I) for p in P]
    @lru_cache(None)
    def mv(x,k):return sum(1<<j for i,j in enumerate(acts[k]) if x>>i&1)
    def canon(d,bs):return min((tuple(mv(x,k) for x in d),tuple(sorted(tuple(mv(x,k) for x in b) for b in bs))) for k in range(len(P)))
    @lru_cache(None)
    def project(x):return sum(B.eval(x,s)<<i for i,s in enumerate(I))
    def decode(st):
        d,bs=st;return canon(list(map(project,d)),[tuple(map(project,b)) for b in bs])
    level={canon(*trim((A,)*4,[tuple(b if j>>i&1 else A for i in o) for j,b in raw],True))}
    for tab in tabs:
        pred={decode(s):Counter({decode(t):v for t,v in T.items()}) for s,T in tab.items()};assert len(level)==len(tab) and set(pred)==level
        nxt=set()
        for d,bs in level:
            ref=Counter()
            for z in range(len(I)):
                if d[0]>>z&1:
                    t=trim(d[1:],[b[1:] for b in bs if b[0]>>z&1],True)
                    if t is not None:ref[canon(*t)]+=1
            assert ref==pred[d,bs];nxt.update(ref)
        level=nxt

if __name__=='__main__':
    g=list(parents())[1];B,P,tabs,layer,stats=symbolic(g);check(g,B,P,tabs)
    for tab,stat in zip(tabs,stats):print('sources, targets, nonzeros, atom size histogram',len(tab),len(set().union(*tab.values())),sum(map(len,tab.values())),dict(stat))
    from ramsey_mixed_rectangle_kernel import direct
    masses=[Counter({next(iter(tabs[0])):1})]
    for tab in tabs:
        nxt=Counter()
        for s,w in masses[-1].items():
            for t,k in tab[s].items():nxt[t]+=w*k
        masses.append(nxt)
    assert masses[-1]==layer and sum(layer.values())==len(direct(g,(2,1,0,0)))
    print('named mass by depth',[sum(L.values()) for L in masses])
    import sys
    if '--csv' in sys.argv:
        import csv
        from pathlib import Path
        T=tabs[1];cols=sorted(masses[2]);initial=next(iter(tabs[0].values()))
        with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
            writer=csv.writer(f);writer.writerow(['source','one_label_prefixes']+[f'D{i+1}' for i in range(len(cols))]);writer.writerows([f'S{i+1}',initial[s]]+[T[s][t] for t in cols] for i,s in enumerate(sorted(T)))
        with Path(__file__).with_name('ramsey_symbolic_orbit_tail.csv').open('w',newline='') as f:
            writer=csv.writer(f);writer.writerow(['source_depth','source','named_source_prefixes','target','weight'])
            for depth,left,right in [(2,'D','E'),(3,'E','F')]:
                dest={s:f'{right}{i+1}' for i,s in enumerate(sorted(masses[depth+1]))}
                for i,s in enumerate(sorted(masses[depth])):
                    for t,w in sorted(tabs[depth][s].items()):writer.writerow([depth,f'{left}{i+1}',masses[depth][s],dest[t],w])
