"""Translation-equivariant map of the balanced negative six-sets in two 21-label graphs."""
from itertools import product

LEFT = {1, 3, 8}
RIGHT = {2, 3, 10}


def compatible(d, a, b, positive):
    return all(min((y-x) % 21, (x-y) % 21) not in positive
               for x in (0, 3*a) for y in (d, d+3*b))


def records(positive):
    """A record gives the pair types and starting labels in the three residue classes."""
    allowed = {(a,b): [d for d in range(1,21,3) if compatible(d,a,b,positive)]
               for a,b in product((2,3),repeat=2)}
    for t in product((2,3),repeat=3):
        for gaps in product(*(allowed[t[i],t[(i+1)%3]] for i in range(3))):
            if sum(gaps)%21==0:
                for start in range(0,21,3):
                    yield t, (start,(start+gaps[0])%21,(start+gaps[0]+gaps[1])%21)


def image(record):
    t,x=record
    gaps=tuple((x[(i+1)%3]-x[i])%21 for i in range(3))
    if gaps==(7,7,7):
        assert t==(3,3,3)
        return (2,2,2),x
    if 2 in t:
        i=t.index(2)
        new=(13,13,16)
    else:
        i=gaps.index(7)
        new=(13,4,4) if gaps[(i+1)%3]==16 else (16,13,13)
    y=list(x)
    for j in range(2):
        y[(i+j+1)%3]=(y[(i+j)%3]+new[j])%21
    return t,tuple(y)


def translate(record):
    t,x=record
    return t[-1:]+t[:-1],tuple((j+1)%21 for j in x[-1:]+x[:-1])


if __name__=='__main__':
    left,right=set(records(LEFT)),set(records(RIGHT))
    assert len(left)==len(right)==70 and {image(r) for r in left}==right
    assert all(image(translate(r))==translate(image(r)) for r in left)
    print('70 balanced six-sets on each side; bijection commutes with translation')
