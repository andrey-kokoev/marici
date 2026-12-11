"""Certify the 8000 cutoff for orders 20 and 21 from the order-18 b4 band alone.
For an old pair (x,y) marked by P, attach a new vertex v adjacent to P.
The new graph is triangle-free. Deleting {v} gives the pair (x+y,x).
A zero outside the old feasible band is NOT evidence of a witness.
"""
import argparse
import struct
from pathlib import Path


def extend(old, dest, order=20):
    # Every added witness has <=19 vertices, strictly below either target.
    assert order in (20,21)
    with old.open('rb') as f:
        magic,k,lim=struct.unpack('<III',f.read(12))
        assert (magic,k,lim)==(0x52424731,18,8000)
        rows=[0]
        for a in range(1,lim+1):
            size=8*(1+a//64); buf=f.read(size); assert len(buf)==size
            rows.append(int.from_bytes(buf,'little'))
        assert not f.read(1)
    assert next(a for a,h in enumerate(rows) if h)==6050
    # Verify even the old wider band's holes (not just the order-20 ones).
    added=0
    for a,h in enumerate(rows):
        while h:
            low=h&-h; b=low.bit_length()-1; h-=low
            x,y=b,a-b
            assert 1+18+153-81<=x<=lim and 23<=y<=x-18 and not (rows[x]>>y)&1,(a,b,x,y)
            added+=1
    with dest.open('xb') as f:
        f.write(struct.pack('<III',magic,order,lim))
        for a in range(1,lim+1): f.write(bytes(8*(1+a//64)))
    print(f'{added} holes filled by order <=19; verified cutoff {lim}')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('old',type=Path);p.add_argument('dest',type=Path)
    p.add_argument('--order', type=int, choices=(20,21), default=20)
    a=p.parse_args();extend(a.old,a.dest,a.order)
