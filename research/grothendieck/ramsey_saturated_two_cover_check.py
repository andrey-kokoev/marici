"""Run with the compiled ramsey_saturated_two_cover executable as argv[1]."""
import csv
from pathlib import Path
from subprocess import check_output
import sys


def matchable(columns):
    reachable = {0}
    for mask in columns:
        following = set()
        for used in reachable:
            free = mask & ~used
            while free:
                bit = free & -free
                following.add(used | bit)
                free ^= bit
        reachable = following
    return bool(reachable)


def admits(a, linked, p, q, r, z):
    # The neighbors of the cover vertices have only four row types. With
    # these fixed, the board maximal under adding allowed edges suffices.
    full = (1 << a)-1
    for both in range(1 if linked else a+1):
        for first in range(a-both+1):
            for second in range(a-both-first+1):
                common = (1 << both)-1
                x = common | (((1 << first)-1) << both)
                y = common | (((1 << second)-1) << (both+first))
                columns = [(1,full^x)]*p + [(2,full^y)]*q + [(3,full^(x|y))]*r + [(0,full)]*z
                if all(matchable(([x] if t&1 else [])+([y] if t&2 else [])+
                                 [mask for kind,mask in columns if not kind&t])
                       for t in range(3 if linked else 4)):
                    return True
    return False


if __name__ == '__main__':
    with Path(__file__).with_name('ramsey_saturated_degree.csv').open(newline='') as f:
        audit = {(int(r['labels']),int(r['alpha'])):int(r['rejected']) for r in csv.DictReader(f)}
    for a in (3,4,5):
        total = excess = 0
        for row in csv.reader(check_output([sys.argv[1], str(a)], text=True).splitlines()):
            if row[0]=='type':
                _,linked,p,q,r,z,tau,boards=map(int,row[1:])
                assert admits(a,linked,p,q,r,z)==bool(boards)
                if a==5:
                    impossible=(max(p+r,q+r)==5 or r==4 and z==1 or sorted((p,q))==[1,4])
                    assert impossible==(boards==0)
            else:
                _,tau,shapes,passing,contribution=map(int,row[1:])
                total+=contribution
                excess+=(tau-1)*contribution
                print(a,tau,shapes,passing,contribution)
        assert total==audit[2*a+3,a]
        print(f'a={a}: {total} rejections; counting witnesses instead adds {excess}')
