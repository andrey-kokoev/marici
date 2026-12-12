"""Fourth Y row after three appends on continuing N-growth steps."""
from frontier_first_contact import marked_prefix


def fourth_y_row(live,order,mark):
    old=order[:-3];p,q,r=order[-3:];V=set(old);g={v:live[v]&V for v in old}
    cycle,band=marked_prefix(g,old,mark);tail,head=mark
    b,=(g[tail]&cycle)-{head};a,=(g[b]&cycle)-{tail};x,=(g[a]&g[tail]&band)-{b}
    if q in live[r]:
        # Retain the ends from the preceding row, not its middle.
        spoke,=(g[b]&band)-cycle;tip,=(g[head]&cycle)-{tail}
        rim=band-cycle;outer=V-band
        return {a,spoke,tail,tip,p,q,r}|(outer-live[p])|{v for v in outer if rim<=g[v]}
    sq=(a,b,tail,x);S=set(sq);rank={v:i for i,v in enumerate(old)}
    paths=[(u,v,w) for u,v in zip(sq,sq[1:]+sq[:1]) for w in (g[v]&band)-S
           if (g[u]&g[w]&band)=={v} and not any({u,w}<=live[z] for z in (p,q,r))]
    u,v,w=min(paths,key=lambda z:tuple(rank[i] for i in z));far,=(g[v]&S)-{u};arm,=(g[far]&band)-S
    return {p,u,w,arm}
