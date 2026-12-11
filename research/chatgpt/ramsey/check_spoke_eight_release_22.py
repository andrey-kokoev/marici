"""21 -> 22. Miss the inherited eight. Unit deductions alone fill ALL
remaining contacts. Separate controls: all unrestricted [4,5] single-row
extensions, a cap certificate, and the fixed ring-family continuation test."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from pysat.solvers import Solver
from check_spoke_arm_pair_write import build_to_19,source_copy,write_pair,append_rows,cliques,finish,verify


def write(g,eight):
    v=set(range(len(g)));first=set();second=set(eight);waves=[]
    tris=cliques(g,v,3,True);fours=cliques(g,v,4,False)
    while len(first|second)<len(v):
        new_first={next(iter(q-second)) for q in fours if len(q-second)==1}-first
        new_second={next(iter(t-first)) for t in tris if len(t-first)==1}-second
        assert new_first or new_second,'incomplete write';first|=new_first;second|=new_second;assert first.isdisjoint(second);waves.append((sorted(new_first),sorted(new_second)))
    assert not any(t<=first for t in tris) and not any(q<=second for q in fours);return first,waves


def audit():
    g,S,A=build_to_19();pair,_,_=write_pair(g,source_copy(g,S,A,13));g=append_rows(g,pair);r,waves=write(g,A);V=set(range(len(g)));perm=sorted(V);Random(221).shuffle(perm);pi=lambda ns:{perm[i] for i in ns};h=[set() for _ in perm]
    for i,ns in enumerate(g):h[perm[i]]=pi(ns)
    assert write(h,pi(A))[0]==pi(r)
    receipt=Path(__file__).with_name('spoke_tip_split_42.json');d=json.loads(receipt.read_text());out=append_rows(g,[r]);assert [sorted(i for i in out[j] if i<j) for j in range(22)]==d['first_contacts_per_row'][:22];verify(receipt)
    cnf=[[-i-1 for i in t] for t in cliques(g,V,3,True)]+[[i+1 for i in q] for q in cliques(g,V,4,False)];rows=[]
    with Solver(name='cadical195',bootstrap_with=cnf) as s:
        while s.solve():
            m=set(s.get_model());z={i for i in V if i+1 in m};rows.append(z);s.add_clause([-i-1 if i in z else i+1 for i in V])
    assert [z for z in rows if not z&A]==[r];common=set.intersection(*rows);miss=V-set.union(*rows);edge,=cliques(g,common,2,True);tri=cliques(g,miss,3,False)[0];assert len(rows)==6
    survivors=[z for z in rows if finish(frozenset(d['ordinary_first_distances']),append_rows(g,[z]))];assert survivors==[r];print('waves (meet,miss)',waves,'write',sorted(r),'old first edge',sorted(edge),'old second triangle',sorted(tri),'legal/fit 42',len(rows),len(survivors))
if __name__=='__main__':audit()
