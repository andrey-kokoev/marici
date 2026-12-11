"""Merge complete graph6 shards. OR flags by *pair*, never sum shard residuals."""
import argparse
from collections import Counter
from pathlib import Path


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('files',nargs='+',type=Path);args=p.parse_args()
    mask={};count=0
    for path in args.files:
        with path.open() as f:
            z,w,c=map(int,next(f).split());assert z==w==0;count+=c
            for line in f:
                a,b,flag=map(int,line.split());assert 1<=b<=a and 0<flag<8
                mask[a,b]=mask.get((a,b),0)|flag
    hist=Counter(mask.values());old=sum(c for m,c in hist.items() if m&1)
    print('graph records:',count,'old pairs:',old,'new pairs:',len(mask)-old,'new with reducible witness:',hist[2]+hist[6])
    print('new a=b:',sum(a==b and not m&1 for (a,b),m in mask.items()),'new with both witness types:',hist[6]);print('exceptions:',sorted(p for p,m in mask.items() if m==4))


if __name__=='__main__':main()
