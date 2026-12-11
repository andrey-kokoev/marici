"""Ignore all cross-bank links. Can each side embed in the historical frame?"""
from itertools import combinations
from check_birth_path_capacity import fixed

# Sorted witness rows and red guest path of BirthPathRepair.
rows = (430,857,1055,1234,1573)
path = {(0,3),(1,4),(2,3),(2,4)}
V = range(16)
def edge(i,j):
    i,j = sorted((i,j))
    if j < 11: return fixed(i,j)
    if i < 11: return (rows[j-11] >> i) & 1
    return (i-11,j-11) in path

def frame(i,j):
    i,j = sorted((i,j))
    if j < 4: return (j-i)%4 in (1,3)
    if i < 4: return j-i == 4
    return j-i == 2

def placements(side,k):
    def grow(image):
        if len(image)==len(side):
            yield image; return
        x=side[len(image)]
        for y in range(8):
            if y not in image and all((edge(x,z)==k)==frame(y,w) for z,w in zip(side,image)):
                yield from grow(image+(y,))
    return list(grow(()))

if __name__=='__main__':
    for p in V:
        banks=[tuple(x for x in V if x!=p and edge(x,p)==k) for k in (1,0)]
        fits=[placements(side,k) for side,k in zip(banks,(1,0))]
        print(p, [(len(side),len(f)) for side,f in zip(banks,fits)])
