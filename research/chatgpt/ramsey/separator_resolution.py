"""Bounded resolution: combine short clique constraints without assigning any trial edge."""
from check_separator_clique_proof import reduce


def refute(cs,facts):
    rs=reduce(cs,facts);steps=[]
    while rs is not None:
        short={frozenset(c) for c in rs if len(c)<=4};by={}
        for c in short:
            for l in c:by.setdefault(l,[]).append(c)
        add=set()
        for l in by:
            if l<0:continue
            for p in by[l]:
                for q in by.get(-l,()):
                    r=(p-{l})|(q-{-l})
                    if len(r)<=3 and not any(-v in r for v in r) and r not in short:add.add(r)
        if not add:return None
        steps.append(len(add));rs=reduce(rs+list(add),set())
    return steps
