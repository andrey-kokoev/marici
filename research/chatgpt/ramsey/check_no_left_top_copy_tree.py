"""Copy earlier signs to whole columns, branching on the three signs at Q."""
from itertools import product,combinations
import sys
from functools import lru_cache
import json
from check_no_left_top_signs import FILE,data,name,pivot
from check_no_left_short_rule import NAMES

def run():
    rows=data();rules=json.loads(FILE.with_name('no_left_top_star.json').read_text());patterns=list(rules)
    sig=lambda t:''.join('+' if t[1,k]==1 else '-' for k in (10,11,14))
    available=sorted(set.intersection(*(set(ns) for ns,_ in rows))&set(range(15)))
    for block,j in product((1,2),range(15,18)):
        @lru_cache(None)
        def tree(ps):
            es=[(x,t,name((x,j)) in rules[sig(t)]) for _,t in rows if sig(t) in ps for x in available if x//5==block and t.get((x,j))==0]
            for k,rev in product([None]+available,(False,True)):
                if all((v:=2 if k is None else t.get(tuple(sorted((x,k))),0)) and ((v==1)^rev)==s for x,t,s in es):return 1,(k,rev)
            best=(100,None)
            for i in range(3):
                a=tuple(p for p in ps if p[i]=='+');b=tuple(p for p in ps if p[i]=='-')
                if not a or not b:continue
                n,y=tree(a);m,z=tree(b)
                if n+m<best[0]:best=n+m,('test',i,y,z)
            return best
        print(block,NAMES[j],tree(tuple(patterns)))

def verify():
    for ns,t in data():
        a,b,c=(t[1,j]==1 for j in (10,11,14));out=t.copy()
        for (x,j),v in t.items():
            if v or (x,j)==pivot:continue
            assert 15<=j<=17
            def copy(k,reverse=True):
                z=t[tuple(sorted((x,k)))];assert z in (1,2)
                return 3-z if reverse else z
            if x<5:z=copy(0,j!=15) if j!=17 or a and b and c else 1
            elif x<10:
                if j==15:z=copy(1,False) if not a or (not b and c) else copy(0)
                elif j==16:z=copy(1 if b and not c else 3)
                else:z=copy(3) if a and b and c else 2
            else:
                assert x<15
                if j==15:z=copy(1) if c else 2
                elif j==16:z=copy(2 if b and c else 1)
                else:z=copy(3,b) if a and c else copy(2)
            out[x,j]=z
        for q in combinations(ns,4):assert {out[e] for e in combinations(q,2) if e!=pivot}=={1,2}
    print('All top pairs checked without the five-row table.')

if __name__=='__main__':
    verify()
    if '--derive' in sys.argv:run()
