"""Check the boundary of two hinge routes. Keep copy provenance; glue fixed hinge edges only. Test face filling as a separate premise."""
from collections import defaultdict,Counter
from reflected_edge_walk import Walk,leg
from check_cga_isolated_root import shape,axes,flip


def edge(p,q):return tuple(sorted((p,q)))
def chain(path):
    out=Counter()
    for u,v in zip(path,path[1:]):out[edge(u,v)]+=1 if u<v else -1
    return {e:k for e,k in out.items() if k}


def comparisons():
    # Enter the seed through P in copy AP; leave through R in copy RS.
    for enter,leave in [((1,0),(2,3,4)), ((2,1,0),(2,1,0))]:
        left,right=leg((3,),enter),leg((1,),leave)
        yield tuple(Walk(left+leg((),middle)+right) for middle in [(0,1,2),(0,4,3,2)])


if __name__=='__main__':
    copies=[shape]+[tuple(flip(p,s) for p in shape) for s in axes];P,Q,R,S,A=shape
    faces=[chain(c+(c[0],)) for c in copies];owners=defaultdict(set)
    for i,f in enumerate(faces):
        for e in f:owners[e].add(i)
    shared={e:f for e,f in owners.items() if len(f)>1}
    assert shared=={edge(shape[k],shape[(k+1)%5]):{0,k} for k in range(1,5)}
    v=set().union(*copies);assert (len(v),len(owners),len(faces))==(17,21,5)
    # The copy attaching along each hinge intersects the preceding complex only there.
    live=set(shape)
    for k,c in enumerate(copies[1:],1):
        assert live.intersection(c)=={shape[k],shape[(k+1)%5]};live.update(c)
    for first,second in comparisons():
        loop=first.compare(second)
        assert all(edge(s.start,s.end) in owners for s in loop.steps)
        assert loop.chain(glue_hinges=True)==faces[0]
        print(first.endpoints,'retained steps:',len(loop.steps),'glued chain = oriented seed boundary')
    print('site/edge/face counts',len(v),len(owners),len(faces),'cycle rank',len(owners)-len(v)+1)
