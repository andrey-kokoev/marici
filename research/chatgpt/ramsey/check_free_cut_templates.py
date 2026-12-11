"""Verify portable one-pair ambiguity witnesses. Run --build to regenerate
with SAT. Normal verification uses stored signs and exact geometry only.
Indices follow first occurrence in seed, then admitted reflected copies.
"""
import json,sys
from math import isqrt
from itertools import combinations
from pathlib import Path
from check_free_cut_extensions import cases

FILE=Path(__file__).with_name('free_cut_templates.json')


def groups(hs):
    by={}
    for label,(xs,t) in cases(hs):
        if hs==(0,1,2) and label=='k**2 - 3':continue # separate local impossibility proof
        edges=list(combinations(range(len(xs)),2)); row=tuple(t[e] for e in edges)
        by.setdefault(row,[]).append(label)
    return list(by)


def witness(row,n,pivot=None):
    from pysat.solvers import Solver
    edges=list(combinations(range(n),2));ids={e:i for i,e in enumerate(edges,1)}
    quads=[[ids[e] for e in combinations(f,2)] for f in combinations(range(n),4)]
    fixed=[[i if c==1 else -i] for i,c in enumerate(row,1) if c]
    if 3 in row:return None
    with Solver(name='g4',bootstrap_with=fixed) as s:
        for q in quads:s.add_clause(q);s.add_clause([-i for i in q])
        for i,c in enumerate(row,1):
            if c or (pivot is not None and i-1!=pivot):continue
            gate=len(row)+i
            for q in quads:
                if i in q:
                    tail=[j for j in q if j!=i];s.add_clause([-gate]+tail);s.add_clause([-gate]+[-j for j in tail])
            if s.solve(assumptions=[gate]):
                model=set(s.get_model());return ''.join('+' if j in model else '-' for j in range(1,len(row)+1)),i-1


def valid(w,row,n):
    text,idx=w
    if len(text)!=len(row) or set(text)-{'+','-'} or not 0<=idx<len(row) or row[idx]:return False
    signs=[1 if x=='+' else 2 for x in text]; edges=list(combinations(range(n),2));t=dict(zip(edges,signs))
    if any(c not in (0,v) for c,v in zip(row,signs)):return False
    pivot=edges[idx]
    return all(len({t[e] for e in combinations(f,2) if e!=pivot})==2 for f in combinations(range(n),4))


def main(build):
    data={} if build else json.loads(FILE.read_text())
    for m in (1,2,3):
        for hs in combinations(range(4),m):
            key=''.join(map(str,hs)); rows=groups(hs)
            def order(r):
                n=(1+isqrt(1+8*len(r)))//2
                assert n*(n-1)//2==len(r)
                return n
            if build:
                pools=[]
                for r in sorted(rows,key=lambda r:-sum(bool(c) for c in r)):
                    n=order(r)
                    for j,(u,old) in enumerate(pools):
                        if len(u)!=len(r):continue
                        v=tuple(a|b for a,b in zip(u,r)); w=witness(v,n)
                        if w:pools[j]=(v,w);break
                    else:
                        w=witness(r,n);assert w,(key,r);pools.append((r,w))
                data[key]=[w for _,w in pools]
            assert all(any(valid(w,r,order(r)) for w in data[key]) for r in rows)
            print(key,len(rows),'tables;',len(data[key]),'templates',flush=True)
    if build:FILE.write_text(json.dumps(data,indent=1)+'\n')

if __name__=='__main__':main('--build' in sys.argv)
