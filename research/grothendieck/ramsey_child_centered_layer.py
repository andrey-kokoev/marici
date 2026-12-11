"""8 -> 9, no nine-label catalogue input. Four routes to the same full transition table on one
canonical indexing. Verify K(P,C) = d_C(P) |Aut(P)| / |Aut(C)| entry by entry.
Run python ramsey_child_centered_layer.py [--export PATH]. Stdlib only.
"""
from collections import Counter, defaultdict
from math import factorial
from pathlib import Path
import argparse,json
from ramsey_gain_antichain import independent,extend

MET=Counter()

def refine(g,parts):
    while True:
        masks=[sum(1<<i for i in c) for c in parts];p=[]
        for c in parts:
            if len(c)==1:p.append(c);continue
            d=defaultdict(list)
            for i in c:d[tuple((g[i]&m).bit_count() for m in masks)].append(i)
            p.extend(d[k] for k in sorted(d))
        if len(p)==len(parts):return p
        parts=p


def canon(g,parts=None):
    """Canonical adjacency, automorphism order, and one minimizing vertex order.
    Color classes are ordered. Interchangeable twins avoid factorial branching.
    """
    MET['canonical_calls']+=1
    def visit(p):
        MET['search_nodes']+=1;p=refine(g,p)
        for j,c in enumerate(p):
            if len(c)<2:continue
            x=c[0]
            if all((g[x]^g[y])&~((1<<x)|(1<<y))==0 for y in c):
                k,w,o=visit(p[:j]+[[x] for x in c]+p[j+1:]);return k,w*factorial(len(c)),o
            best=None;mass=0
            for x in c:
                k,w,o=visit(p[:j]+[[x],[i for i in c if i!=x]]+p[j+1:])
                if best is None or k<best:best,mass,order=k,w,o
                elif k==best:mass+=w
            return best,mass,order
        o=tuple(c[0] for c in p);return tuple(sum(1<<j for j,y in enumerate(o) if g[x]>>y&1) for x in o),1,o
    return visit(parts if parts is not None else [list(range(len(g)))])


def delete(g,v):
    mask=(1<<v)-1;return tuple((t&mask)|((t>>(v+1))<<v) for i,t in enumerate(g) if i!=v)


def parent_level():
    level=[()]
    for _ in range(8):level=sorted({canon(extend(g,s))[0] for g in level for s in independent(g)})
    return level


def support_orbits(g,rows):
    # Color the selected subset. Equal colored graphs are the same support orbit.
    seen={};n=len(g)
    for s in rows:
        parts=[[i for i in range(n) if (s>>i)&1==b] for b in (0,1)]
        k=s.bit_count(),canon(g,[p for p in parts if p])[0]
        if k not in seen:seen[k]=[s,0]
        seen[k][1]+=1
    return seen.values()


def degree_ok(g,s):
    d=s.bit_count();return all(t.bit_count()+((s>>i)&1)>=d for i,t in enumerate(g))


def v_orbits(g,p):
    # Refinement classes are orbit supersets. Resolve only unresolved ties.
    out=[]
    for c in p:
        x=c[0]
        if len(c)==1 or all((g[x]^g[y])&~((1<<x)|(1<<y))==0 for y in c):out.append(c);continue
        groups=defaultdict(list)
        for x in c:groups[canon(g,[[x],[y for y in range(len(g)) if y!=x]])[0]].append(x)
        out.extend(groups[k] for k in sorted(groups))
    return out


def fingerprint(g):
    degrees=[r.bit_count() for r in g]
    return tuple(sorted(tuple(sorted(degrees[j] for j in range(len(g)) if r>>j&1)) for r in g))


def layer(level,mode):
    parents=set(level);reverse=mode.startswith('child');aut={g:canon(g)[1] for g in level} if reverse else {};idx={}
    if mode=='child-index':
        for g in level:
            f=fingerprint(g);idx[f]=None if f in idx else g
    mat=Counter();accepted=set();gen=0;incoming=0
    for g in level:
        I=independent(g);MET['labeled_supports']+=len(I)
        if reverse:
            rows=[s for s in I if degree_ok(g,s)];MET['degree_reject_labeled']+=len(I)-len(rows)
        else:rows=I
        moves=((s,1) for s in rows) if mode=='direct' else support_orbits(g,rows)
        for s,w in moves:
            gen+=1;h=extend(g,s)
            if not reverse:mat[g,canon(h)[0]]+=w;continue
            # Canonical deletion orbit: first orbit of the first stable color
            # class (minimum degree). No catalogue or visited set chooses it.
            parts=refine(h,[list(range(len(h)))]);orbs=v_orbits(h,parts) if len(g) in parts[0] else []
            if not orbs or len(g) not in orbs[0]:
                MET['canonical_reject_orbits']+=1;continue
            c,ac,_=canon(h);assert c not in accepted;accepted.add(c)
            for orb in orbs:
                deleted=delete(h,orb[0]);p=idx[fingerprint(deleted)] if idx else None
                if p is None:p=canon(deleted)[0]
                else:MET['unique_parent_hits']+=1
                assert p in parents
                weight,remainder=divmod(len(orb)*aut[p],ac);assert not remainder
                if (p,c) in mat:MET['extra_deletion_orbits_same_entry']+=1
                mat[p,c]+=weight;incoming+=1
    MET.update(candidates=gen,deletion_orbits=incoming)
    return mat


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--export',type=Path);args=parser.parse_args()
    level=parent_level();assert len(level)==410
    mat=layer(level,'direct')
    for mode in ('orbit','child','child-index'):assert layer(level,mode)==mat
    child=sorted({c for _,c in mat});pi={g:i for i,g in enumerate(level)};ci={g:i for i,g in enumerate(child)}
    entries=sorted((pi[g],ci[c],w) for (g,c),w in mat.items())
    pa=[factorial(8)//canon(g)[1] for g in level];ca=[factorial(9)//canon(g)[1] for g in child]
    aa=[max(map(int.bit_count,independent(g))) for g in level];ab=[max(map(int.bit_count,independent(g))) for g in child];pop=Counter();arrows=Counter()
    for i,j,w in entries:pop[j]+=pa[i]*w;arrows[ab[j]-aa[i]]+=pa[i]*w
    assert [pop[i] for i in range(len(child))]==ca and set(arrows)=={0,1};print('verified entries, labeled population stay/gain',len(entries),arrows[0],arrows[1])
    if args.export:args.export.write_text(json.dumps(dict(parent_adjacency=level,child_adjacency=child,parent_grade=aa,child_grade=ab,entries_parent_child_weight=entries),separators=(',',':')),encoding='utf8')

if __name__=='__main__':main()
