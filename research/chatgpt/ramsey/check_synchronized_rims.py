"""Compare a forward synchronized-walk constructor with the blank-panel solver."""
from check_blank_panel_rows import V, f, squares, mask, extensions


def around(root, tip):
    def rim(i,j): return i!=j and f(i,j) and squares(i,j)==1
    assert rim(root,tip)
    cycle=[root,tip]
    while True:
        b,c=cycle[-2:]
        d,=(v for v in V if rim(c,v) and v!=b)
        if d==root:break
        assert d not in cycle
        cycle.append(d)
    assert set(cycle)==set(V)
    return cycle


def fill(source,target):
    q=[None]*len(source)
    for x,b,c,d in zip(source,target,target[1:]+target[:1],target[2:]+target[:2]):
        a,=(v for v in V if v!=b and f(b,v) and squares(b,v)==2)
        q[x]=mask((a,b,c,d))
    return tuple(q)


if __name__=='__main__':
    def rooted(x): return [around(x,y) for y in V if y!=x and f(x,y) and squares(x,y)==1]
    panels={fill(src,dst) for src in rooted(0) for b in V for dst in rooted(b)}
    assert panels==set(extensions()) and len(panels)==32
    print('every legal panel is obtained by synchronized walks on the two rims')
