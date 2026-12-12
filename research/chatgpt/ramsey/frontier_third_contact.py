"""Candidate third Y row for growth in N. No target or candidate child input."""
from frontier_first_contact import marked_prefix


def third_y_row(live,order,mark):
    old=order[:-2];p,q=order[-2:];V=set(old);g={v:live[v]&V for v in old}
    cycle,band=marked_prefix(g,old,mark);tail,head=mark
    b,=(g[tail]&cycle)-{head};a,=(g[b]&cycle)-{tail}
    if live[q]&V==cycle-{a}:
        # Second entrant copied the seed path. Use the edge beyond the head
        # to read the outer contacts; distinguish spokes within the band.
        tip,=(g[head]&cycle)-{tail}
        spokes={v for v in band-cycle if len(g[v]&band)==2}
        outer=(V-band)&live[p]&g[head]&g[tip]
        return {a,b,q}|spokes|outer
    other=(g[a]&g[tail])-{b}
    if not other:
        assert {a,tail,p}<=live[q]
        return {b,p}
    x,=other;square=(a,b,tail,x);S=set(square);rank={v:i for i,v in enumerate(old)}
    paths=[(u,v,w) for u,v in zip(square,square[1:]+square[:1]) for w in g[v]-S
           if (g[u]&g[w])=={v} and not {u,w}<=live[q]]
    u,v,w=min(paths,key=lambda z:tuple(rank[k] for k in z));far,=(g[v]&S)-{u};spoke,=g[far]-S
    return {p,u,w,spoke}
