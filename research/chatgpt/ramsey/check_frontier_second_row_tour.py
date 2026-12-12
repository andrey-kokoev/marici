"""Substitute the two contact readers and run both ordered tours twice."""
from check_frontier_diagonal_full_tour import state,State,up,down,cut,pentagon,graph,write_step,extend_source
from check_frontier_flag_marked_return import push,pull,inverse
from frontier_first_contact import first_y_row
from frontier_second_contact import second_y_row


def updated(s,third=None):
    g=graph(s);m=s.mark;n=len(g);r=first_y_row(g,s.sites,m)
    live={v:g[v]|({n} if v in r else set()) for v in g};live[n]=set(r)
    z=second_y_row(live,s.sites+(n,),m)
    if third is None:return r,z,None
    for v in z:live[v].add(n+1)
    live[n+1]=set(z)
    return r,z,third(live,s.sites+(n,n+1),m)


def step(s,phase,diagonal,third=None):
    if phase==1 and diagonal:return up(s)
    if phase==2 and not diagonal:return push(s)
    r,z,w=updated(s,third);g=graph(s);m=s.mark;n=len(g)
    if phase<2:
        k,count=[(4,8),(5,13)][phase]
        h,stats=write_step(g,m,s.tag,k,count,first_y=r,second_y=z,third_y=w);assert not stats[-1]
        out=state(h,m,5 if s.tag is None else s.tag)
        ref=state(write_step(g,m,s.tag,k,count)[0],m,out.tag)
    else:
        eight=cut(s,8);five=pentagon(eight)
        _,matrix,_=extend_source([g[v] for v in s.sites],set(five.sites),set(eight.sites),(4,4),first_y=r,second_y=z,third_y=w)
        out=State(tuple(range(24)),m,s.tag,frozenset(q for q,b in matrix.items() if b));ref=up(s)
    assert out==ref and z==graph(ref)[n+1]&set(range(n+1))
    if w is not None:assert w==graph(ref)[n+2]&set(range(n+2))
    return out


def run(third=None):
    seed={i:{(i+1)%5,(i-1)%5} for i in range(5)}
    for i in seed:
        for j in seed[i]:
            for diagonal in (False,True):
                s=state(seed,(i,j),None);seen={}
                def visit(s):assert seen.setdefault(len(s.sites),s)==s
                visit(s)
                for _ in range(2):
                    for phase in range(3):s=step(s,phase,diagonal,third);visit(s)
                    if diagonal:
                        for _ in range(3):s=down(s);visit(s)
                    else:
                        s=pull(s);visit(s);(g,t),=inverse(graph(s),s.mark,s.tag,5,8);s=state(g,s.mark,t)
                        visit(s);s=pentagon(s);visit(s)
    print('Rows checked through',2 if third is None else 3,'on all 30 operands; completed writes and both double tours passed.')

if __name__=='__main__':run()
