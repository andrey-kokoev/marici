"""Second Y row for growth in N. Input is the ordered live graph after the first append."""
from frontier_first_contact import marked_prefix


def second_y_row(live,order,mark):
    old=order[:-1];p=order[-1];V=set(old);g={v:live[v]&V for v in old}
    cycle,_=marked_prefix(g,old,mark);tail,head=mark
    b,=(g[tail]&cycle)-{head};a,=(g[b]&cycle)-{tail}
    path=cycle-{a}
    if any(path<=g[v] for v in live[p]&V):return path
    other=(g[a]&g[tail])-{b}
    if not other:return {a,tail,p}
    x,=other;square=(a,b,tail,x);S=set(square);rank={v:i for i,v in enumerate(old)}
    paths=[(u,v,w) for u,v in zip(square,square[1:]+square[:1]) for w in g[v]-S if (g[u]&g[w])=={v}]
    u,v,w=min(paths,key=lambda q:tuple(rank[z] for z in q))
    far,=(g[v]&S)-{u}; spoke,=g[far]-S
    return {p,u,w,spoke}
