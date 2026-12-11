"""How many opposite-bank contact columns survive a whole first bank?"""
from check_receipt_pivot_embedding import receipt, masks, embeddings
from check_blank_panel_rows import extensions
from check_tip_bank_walk import red


def audit():
    host=receipt();V=(1<<len(host))-1;bank=masks(8,red)
    patterns=[{sum(1<<i for i,r in enumerate(rows) if r>>j&1) for j in range(8)} for rows in extensions()]
    assert len(patterns)==32 and all(len(q)==8 for q in patterns)
    peak=[0,0]; witnesses=[None,None]
    for p,neigh in enumerate(host):
        other=V & ~(neigh|1<<p); opposite=[V & ~(r|1<<i) for i,r in enumerate(host)]
        for reverse,(g,domain,pool) in enumerate(((host,neigh,other),(opposite,other,neigh))):
            seen=set()
            for a in embeddings(bank,g,domain):
                key=frozenset(a)
                if key in seen:continue
                seen.add(key)
                # g uses active color of first bank (reverse = swap colors).
                contacts={sum(1<<i for i,u in enumerate(a) if g[x]>>u&1) for x in range(len(host)) if pool>>x&1}
                for needed in patterns:
                    n=len(contacts&needed)
                    if n>peak[reverse]:peak[reverse]=n;witnesses[reverse]=(p,a)
    print('max distinct required columns present (ignoring opposite internal edges):',peak,flush=True)
    print('maximizers',witnesses)
    assert peak==[3,3]

if __name__=='__main__':audit()
