"""Compare the forward ordered comparison to a reader with no seed links."""
from ramsey_relational_extensions import next_states


def read_star(centre_neighbours, neighbours, centre, tail):
    x,=centre_neighbours
    ends=neighbours(x)-{centre}
    if len(ends)!=2 or tail not in ends:return None
    other,=ends-{tail}
    return tail,other


def audit():
    # Abstract pentagon in cycle order; the centre has no first-sign links.
    cycle='abcde';o='o';x='x';g={v:{cycle[i-1],cycle[(i+1)%5]} for i,v in enumerate(cycle)};g[o]=set()
    for tail in cycle:
        for head in g[tail]:
            n,=g[head]-{tail};image,=g[n]-{head};wanted=(tail,image)
            legal=decoded=match=0
            for h,m in next_states(g,(tail,head),x,(3,4)):
                legal+=1
                def only_new(v):
                    assert v==x
                    return h[v]
                pair=read_star(h[o],only_new,o,tail)
                decoded+=pair is not None;match+=pair==wanted
            assert (legal,decoded,match)==(11,2,1)
    print('10 marks: 11 legal rows, 2 decodable ordered pairs, 1 exact match per mark')

if __name__=='__main__':audit()
