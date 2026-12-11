"""Collect two-gap powers and verify from shapes and a distinct one-stay formula.
Usage: python3 ramsey_stay_crossing.py /tmp/ramsey-cross [--export]
"""
from collections import Counter
from itertools import product
from math import comb,factorial,perm
from pathlib import Path
import json,subprocess,sys
from ramsey_reachable_word_basis import code,delete,aut,grade,order_counts_cached
from ramsey_gain_antichain import independent,extend


def coefficients(exe,g):
    rows=subprocess.check_output([exe,*map(str,g)],text=True);out=Counter()
    for line in rows.splitlines():
        r,h,j,d,w=map(int,line.split())
        for t in range(h+1):
            n=r+h-t
            for B in range(n+1):out[B,j+t,d]+=w*comb(h,t)*comb(n,B)*(-1)**(r+h-B)
    return {key:w for key,w in out.items() if w}


def profile(table,a):
    c=Counter()
    for (B,p,d),w in table.items():
        if p<=a:c[d]+=w*perm(a,p)*B**(a-p)
    return {d:w for d,w in sorted(c.items()) if w}


def value(tab,a,b):return sum(w*d**b for d,w in profile(tab,a).items())


def main(exe,export=False):
    root=Path(__file__).parent;D=json.loads((root/'ramsey_shape_layer_8_9.json').read_text());G={8:list(map(tuple,D['parent_adjacency'])),9:list(map(tuple,D['child_adjacency']))}
    for n in (7,6,5):G[n]=sorted({code(delete(g,j)) for g in G[n+1] for j in range(n+1)})
    obj={};ref={n:Counter() for n in G};ref[10]=Counter()
    for n,gs in G.items():
        for g in gs:
            a=grade(g);cnt=order_counts_cached(g) if n-a==4 or n==9 and n-a==3 else {}
            for u,x in cnt.items():
                if n-a==4:ref[n][u]+=x//aut(g)
            if n==9 and cnt:
                I=independent(g);M=[s for s in I if s.bit_count()==a];inc=sum(any(not s&m for m in M) for s in I)
                e,m=('I',inc) if n-a==4 else ('S',len(I)-inc)
                for u,x in cnt.items():ref[10][u+e]+=x//aut(g)*m
    for u in ('IISSS','IIISSS'):
        src=[(g,order_counts_cached(g).get(u,0)//aut(g)) for g in G[len(u)] if grade(g)==len(u)-3];src=[(g,w) for g,w in src if w];tab=Counter();byshape=[]
        for g,w in src:
            c=coefficients(exe,g);byshape.append(c)
            for x,z in c.items():tab[x]+=w*z
        tab={x:w for x,w in tab.items() if w};checks=0
        for a,b in product(range(6),repeat=2):
            word=u+'I'*a+'S'+'I'*b
            if len(word)<=10:assert value(tab,a,b)==ref[len(word)].get(word,0),(word,value(tab,a,b),ref[len(word)].get(word,0));checks+=1
        # Check the complete length-r row using the earlier independent four-family
        # decomposition. Covers a,b not used in small shape-catalogue checks.
        from ramsey_full_stay_row import row
        for r in (5,7):
            predicted=Counter()
            for g,w in src:
                I=independent(g);A=grade(g);M=[s for s in I if s.bit_count()==A];N=[s for s in I if s.bit_count()==A-1]
                old,_=row(I,M,N,r)
                for j,z in enumerate(map(sum,zip(*old.values()))):predicted[j]+=w*z
            assert all(value(tab,j,r-j-1)==predicted[j] for j in range(r))
        obj[u]={'sources':len(src),'initial_mass':sum(w for g,w in src),'terms':[[*x,z] for x,z in sorted(tab.items())]}
        print(u,len(src),'sources;',obj[u]['initial_mass'],'labeled parents;',len(tab),'terms; catalogue checks:',checks,'; independent rows 5,7',flush=True)
        for a in (0,1,2):print(a,profile(tab,a),[value(tab,a,b) for b in (0,1,2)],flush=True)
    src=(18,5,10,20,9)
    for i in range(3):src=extend(src,0)
    for s,total in [(32,33),(96,22)]:
        g=extend(src,s);assert grade(g)==grade(src);I=independent(g);M=[s for s in I if s.bit_count()==grade(g)];assert sum(any(not x&m for m in M) for x in I)==total
    # Same complete pure-increase profile, different crossing: both graphs have
    # just the two sides as maxima. In C6 there are three legal opposite pairs.
    from ramsey_gap_formula import pure
    cycle=tuple(1<<((i-1)%6)|1<<((i+1)%6) for i in range(6));bip=(56,56,56,7,7,7)
    for g,z in ((cycle,(3,75,315,8588)),(bip,(0,0,249,7397))):
        assert {b:w for b,w in pure(g).items() if w}=={1:-1,8:2}
        assert order_counts_cached(g)['IIISSS']>0
        tab=coefficients(exe,g);assert tuple(value(tab,a,b) for a,b in ((0,0),(0,1),(1,0),(1,1)))==z
    path=root/'ramsey_stay_crossing.json'
    if export:path.write_text(json.dumps(obj,indent=2)+'\n')
    else:assert obj==json.loads(path.read_text())

if __name__=='__main__':main(sys.argv[1],'--export' in sys.argv)
