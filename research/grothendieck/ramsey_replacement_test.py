"""Exhaustive first-appearance replacement test. Requires igraph and rustc."""
import argparse, os, subprocess
from tempfile import TemporaryDirectory
from pathlib import Path
import igraph as ig


def extend(parents):
    out=set()
    for g in parents:
        n=len(g);degs=[r.bit_count() for r in g];ed=[(v,u) for v in range(n) for u in range(v) if g[v]>>u&1]
        # Delete a minimum-degree vertex in any child. Its parent is in our
        # catalogue and its neighborhood is independent. Retain only these
        # extensions (duplicates are removed by BLISS, not by the filter).
        ind=[0];lim=1+min(degs,default=0)
        for v,row in enumerate(g):ind += [s|1<<v for s in ind if not s&row and s.bit_count()<lim]
        mandatory=[sum(1<<v for v,d in enumerate(degs) if d<h) for h in range(lim+1)]
        for s in ind:
            h=s.bit_count(); mask=mandatory[h]
            if mask&~s:continue
            child=ig.Graph(n+1,ed+[(v,n) for v in range(n) if s>>v&1]);perm=child.canonical_permutation();ids=child.permute_vertices(perm).get_adjlist();out.add(tuple(sum(1<<u for u in vs) for vs in ids))
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('order',type=int);args=p.parse_args()
    with TemporaryDirectory() as tmp:
        exe=Path(tmp)/('test.exe' if os.name=='nt' else 'test');subprocess.run(['rustc','-O','-C','overflow-checks=yes',Path(__file__).with_suffix('.rs'),'-o',exe],check=True)
        proc=subprocess.Popen([exe,str(args.order)],stdin=subprocess.PIPE,text=True);level={()}
        for n in range(args.order):
            print('order',n,'shapes',len(level),flush=True)
            proc.stdin.writelines(' '.join(map(str,g))+'\n' for g in level)
            if n+1<args.order:level=extend(level)
        proc.stdin.close();assert proc.wait()==0


if __name__=='__main__':main()
