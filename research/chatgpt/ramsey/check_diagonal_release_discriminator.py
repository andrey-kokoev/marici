"""Find exact small contact tests for the hard-stop rows at budget 5. A
literal (i,on) describes a bit on the completed first row. Scope: the 1442
minimum-release rows, not all legal rows. Check the learned test on all of them."""
from itertools import combinations as K,product
from check_release_escape_witness import audit

g,F,rs=audit((4,4));N=len(rs);U=(1<<N)-1;bad=sum(1<<j for j,(r,ok) in enumerate(rs) if not ok);cols={i:sum(1<<j for j,(r,ok) in enumerate(rs) if i in r) for i in range(28)};cols={i:m for i,m in cols.items() if m not in (0,U)}
print('variable',list(cols),'individual stats',[(i,(m&bad).bit_count(),m.bit_count()) for i,m in cols.items()]);terms={};covered=0
for k in range(1,6):
    for Q in K(cols,k):
        for bits in product((False,True),repeat=k):
            m=U
            for i,b in zip(Q,bits):m&=cols[i] if b else U^cols[i]
            if m and not m&~bad and m not in terms:terms[m]=tuple(zip(Q,bits));covered|=m
    print('max literals',k,'bad covered',covered.bit_count());
    if covered==bad:break
left=bad;chosen=[]
while left and terms:
    m=max(terms,key=lambda m:(m&left).bit_count());use=m&left
    if not use:break
    chosen.append(terms[m]);print('exclude',terms[m],m.bit_count(),'new',use.bit_count());left^=use
print('unexplained',left.bit_count());assert not left
pairs=[(6,10),(8,15),(6,8),(10,14),(10,15)]
assert all(ok==all(i in r or j in r for i,j in pairs) for r,ok in rs)
# Cost is per companion on F. Retain each actual failing row, not just its mask.
from check_minimum_release_batches import problem
from pysat.card import CardEnc,EncType
pending=[r for r,ok in rs if not ok]
for budget in range(6,len(F)+1):
    s,v=problem(g,2)
    with s:
        s.append_formula(CardEnc.atmost([-v[i,29] for i in F],budget,top_id=max(v.values()),encoding=EncType.seqcounter).clauses)
        rem=[r for r in pending if not s.solve(assumptions=[v[i,28]*(1 if i in r else -1) for i in range(28)])]
    print('first companion cost',budget,len(pending)-len(rem),flush=True);pending=rem
    if not pending:break
print('no companion',len(pending))
