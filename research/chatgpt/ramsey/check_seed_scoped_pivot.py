"""Experimental second write: unchanged-class contacts drawn from the inherited seed.
The incoming first write is from the live contact guard. No completion is an input.
"""
from itertools import combinations
from check_live_contact_guard import trial,bad


def seed_pivot_row(prefix,seed,old_target,target):
    changes=[b-a for a,b in zip(old_target,target)]
    if changes not in ([1,0],[0,1]):raise ValueError('one unit increment required')
    d=changes[0]==1; k=target[0 if d else 1];q=len(prefix)-1
    pool=[i for i in range(q) if (i in prefix[q])==d]
    needs=set()
    for t in combinations(pool,k-2):
        if all((j in prefix[i])==d for i,j in combinations(t,2)):
            opts=frozenset(seed.intersection(t))
            if not opts: return None
            needs.add(opts)
    contacts={min(o) for o in needs if len(o)==1}
    forced=contacts.copy()
    for o in sorted(needs,key=lambda o:(len(o),sorted(o))):
        if contacts.isdisjoint(o):contacts.add(min(o))
    red=set(range(q+1))-contacts if d else contacts
    return red,forced

if __name__=='__main__':
    for n,target in [(13,(3,5)),(17,(4,4))]:
        full,_=trial(n);V=set(range(n+1));h=[r&V for r in full[:n+1]]
        row,forced=seed_pivot_row(h,set(range(5)),target,(4,5));h.append(row)
        for i in row:h[i].add(n+1)
        assert bad(h,n+1) is None
        print(n,'forced unchanged-class contacts',sorted(forced),'first-class row',sorted(row))
