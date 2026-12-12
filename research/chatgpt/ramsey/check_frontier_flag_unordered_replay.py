"""Replay from the selected parent. New site names are sets of old Y neighbors, not slots."""
from check_frontier_flag_unordered_cut import graph,select,state,push,write_step
from check_flag_square_entry import extend_source
from check_square_frontier_chain import inverse


def rename(g,f):return {f[v]:{f[w] for w in ns} for v,ns in g.items()}


def named(g,old):
    f={v:v if v in old else ('row',frozenset(g[v]&old)) for v in g}
    assert len(set(f.values()))==len(g), 'old contacts do not name all new sites'
    return rename(g,f)


def replay(p,m,tag,scan):
    (eight,t),=inverse(p,m,tag,5,8);(five,_),=inverse(eight,m,t,4,5)
    idx={v:i for i,v in enumerate(scan)};assert set(idx)==set(p) and len(idx)==len(scan)
    dense=rename(p,idx)
    _,matrix,_=extend_source([dense[i] for i in range(len(p))],{idx[v] for v in five},{idx[v] for v in eight},(3,5))
    g={i:set() for i in range(24)}
    for (i,j),b in matrix.items():
        if b:g[i].add(j);g[j].add(i)
    h=named(g,set(dense));name=lambda v:scan[v] if isinstance(v,int) else ('row',frozenset(scan[i] for i in v[1]))
    return rename(h,{v:name(v) for v in h}),m,tag


def pull(g,m,tag):
    old=select(g,m,tag);return {v:g[v]&old for v in old},m,tag


def run():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};count=0
    for i in seed:
        for j in seed[i]:
            m=i,j;p,_=write_step(seed,m,None,4,8);p,_=write_step(p,m,5,5,13)
            g=graph(push(state(p,m,5)));target=(named(g,set(p)),m,5)
            source=pull(*target);assert source==(p,m,5)
            for a,b in [(1,0),(12,12),(5,7)]:
                scan=sorted(source[0],key=lambda v:(a*v+b)%13)
                out=replay(*source,scan);assert out==target
                assert pull(*out)==source;count+=1
    print(count,'exact role-named replays and returns')

if __name__=='__main__':run()
