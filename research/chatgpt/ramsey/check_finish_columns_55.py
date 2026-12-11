"""Trial handoff: keep positive entry contacts. Use the two named finish
columns p,q as separate first-contact records. Do not select source columns
by a successful result. Test the inherited mutual link and its alternative."""
from itertools import combinations as K
from check_finish_seat_necessity import parent
from check_pivot_reservation_write import select,write_chart
from check_flag_square_entry import entry_row

def trial(via):
    old=parent(via);c=select(old);_,m,_=write_chart(old,c);V=set(range(24));g=[{j for j in V if i!=j and m[tuple(sorted((i,j)))]} for i in V];S=set(range(5));A=set(range(8));T=A-S
    def mono(q,b):return all((j in g[i])==b for i,j in K(q,2))
    needs=[set(q) for q in K(sorted(V),4) if mono(q,False)];F=set()
    for W in (S,T):
        here=[q for q in needs if q&W];units=set().union(*(q&W for q in here if len(q&W)==1));assert all(q&units for q in here);F.update(units);needs=[q for q in needs if not q&W]
    F.update(v for v in V-A if len(g[v]&T)==1 for t in g[v]&T if any(b in g[a] for a in (g[v]&S)-g[t] for b in (g[t]&S)-g[v]));print(via,'p q',c.p,c.q,'entry first',sorted(F));
    pair=[F|g[u] for u in (c.p,c.q)]
    for u,r in zip((c.p,c.q),pair):
        miss=[tuple(sorted(q)) for q in needs if not r&q];print('source',u,'added',sorted(r-F),'missed',len(miss),'example',miss[:1]);
    for b in (False,True):
        shared=set.intersection(*pair) if b else V-set.union(*pair);block=[q for q in K(sorted(shared),3) if mono(q,b)];print('mutual first?',b,'pair blockers',len(block),'example',block[:1]);
    closed=[r|{u} for r,u in zip(pair,(c.p,c.q))];assert all(all(Q&r for Q in needs) for r in closed)
    for b in (False,True):
        shared=set.intersection(*closed) if b else V-set.union(*closed);block=[q for q in K(sorted(shared),3) if mono(q,b)];print('closed pair mutual first?',b,'block',block[:1])
    # On the same named edge, also test the single row taking the union.
    union=set.union(*pair);miss=[tuple(sorted(q)) for q in needs if not union&q];print('union missed',len(miss),'example',miss[:1]);print('common first triangles already in fixed marks',[q for q in K(sorted(F),3) if mono(q,True)][:1])
if __name__=='__main__':
    for via in ((3,5),(4,4)):trial(via)
