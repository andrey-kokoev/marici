"""Fourth-row test: continue the marked band frontier on both branches. Reference rows only for audit."""
from itertools import combinations
from collections import Counter
from frontier_first_contact import marked_prefix
from check_frontier_diagonal_full_tour import state,graph,up,write_step


def pending(live,order,mark):
    old=order[:-3];entrants=order[-3:];g={v:live[v]&set(old) for v in old}
    cycle,band=marked_prefix(g,old,mark);tail,head=mark
    b,=(g[tail]&cycle)-{head};a,=(g[b]&cycle)-{tail}
    x,=((g[a]&g[tail]&band)-{b});square=(a,b,tail,x);S=set(square)
    paths=[(u,v,w) for u,v in zip(square,square[1:]+square[:1]) for w in (g[v]&band)-S if (g[u]&g[w]&band)=={v}]
    closes=lambda row:{z for z in paths if {z[0],z[2]}<=row}
    used=set().union(*(closes(live[v]) for v in entrants));rank={v:i for i,v in enumerate(old)}
    u,v,w=min(set(paths)-used,key=lambda z:tuple(rank[n] for n in z));far,=(g[v]&S)-{u};spoke,=(g[far]&band)-S
    return {entrants[0],u,w,spoke},closes,used,(u,v,w),band


def run():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};stats=Counter()
    for i in seed:
        for j in sorted(seed[i]):
            m=i,j;e=up(state(seed,m,None));small=write_step(graph(e),m,5,5,13)[0];large=graph(up(up(e)))
            for n,h,Y,N in [(8,small,3,5),(17,large,4,5)]:
                order=tuple(range(n+3));V=set(order);g={v:h[v]&V for v in order};actual=h[n+3]&V
                guess,closes,used,z,band=pending(g,order,m);hit=closes(actual)
                same=hit==closes(g[n+2]);fresh=bool(hit-used)
                # Does even the entire actual band and all three entrant contacts determine the rest?
                alt=None
                for v in set(range(n))-band:
                    r=actual^{v}
                    if not any(all(b in g[a] for a,b in combinations(q,2)) for q in combinations(r,Y-1)) and not any(all(b not in g[a] for a,b in combinations(q,2)) for q in combinations(V-r,N-1)):
                        alt=v;break
                stats[n,guess==actual,fresh,same,alt is not None]+=1
                if m==(0,1):print(n,'next',z,'actual closes',sorted(hit),'previous closed',sorted(closes(g[n+2])),'legal alternate flip',alt)
    print('parent, exact, covers fresh path, repeats previous path set, alternate outside band:',stats)

if __name__=='__main__':run()
