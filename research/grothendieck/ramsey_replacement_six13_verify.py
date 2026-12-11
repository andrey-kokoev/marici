"""Independent audit of the (9014,8445) counterexample to the five-cover prediction.
Optional argument: production run19/b5. No generator needed.
"""
from itertools import chain,repeat
from pathlib import Path
import hashlib,struct,sys


def incidence(c,nonneighbors):
    g=[0]*c
    for w in nonneighbors:
        r=((1<<c)-1)^w; j=len(g);g.append(r)
        for i in range(c):
            if r>>i&1:g[i]|=1<<j
    return g


def check(g,p):
    n=len(g)
    for i,r in enumerate(g):
        assert not(r>>i&1) and not(p>>i&1 and p&r)
        for j,s in enumerate(g):
            assert (r>>j&1)==(s>>i&1) and not(r>>j&1 and r&s)
    # Enumerate independent sets by vertex, not by cover or a lift formula.
    ind=[0]
    for i,r in enumerate(g):ind.extend([s|1<<i for s in ind if not s&r])
    return len(ind),sum(not(s&p) for s in ind)


def main():
    target=(9014,8445);g=incidence(6,[7,11,13,14,19,21,9,10,12,24,40,1,8]);assert len(g)==19
    assert min(r.bit_count() for r in g)>=3 and len(set(g))==19
    reached=1
    while True:
        new=reached
        for i,r in enumerate(g):
            if reached>>i&1:new|=r
        if new==reached:break
        reached=new
    assert reached==(1<<19)-1
    def matching(i,used):
        if i==6:return []
        for j in range(6,19):
            if g[i]>>j&1 and not used>>j&1:
                rest=matching(i+1,used|1<<j)
                if rest is not None:return [j]+rest
        return None
    match=matching(0,0);assert match is not None
    assert check(g,1<<3)==target
    assert target not in {tuple(map(int,line.split())) for line in Path(__file__).with_name('ramsey_replacement_cover5_order19_prediction.txt').read_text().splitlines()}
    # The older positive cover-lookup record run19/cv4 supplies a smaller graph.
    m=[3,1,0,5,2,1,1]+[0]*9; h=incidence(4,chain.from_iterable(repeat(w,v) for w,v in enumerate(m)))
    p=452<<4;assert len(h)==17 and check(h,p)==(8445,569)
    for i in range(17):
        if p>>i&1:h[i]|=1<<17
    h.append(p);assert len(h)==18 and check(h,1<<17)==target
    print('19 vertices: hard graph, cover number 6; matching:',list(enumerate(match)))
    print('verified on 19 and 18 vertices:',target)
    if len(sys.argv)>1:
        path=Path(sys.argv[1]);assert hashlib.sha256(path.read_bytes()).hexdigest()=='1dda3fe6a2bccecfb0144e4cad6fc89da8d82d8accaff801c6fd41e091714b68'
        with path.open('rb') as f:
            magic,n,lim=struct.unpack('<III',f.read(12));assert (magic,n,lim)==(0x52424731,19,14000)
            a,b=target; f.seek(8*sum(1+i//64 for i in range(1,a))+8*(b//64),1)
            assert struct.unpack('<Q',f.read(8))[0]>>(b%64)&1
        print('production b5 marks this pair uncovered')


if __name__=='__main__':main()
