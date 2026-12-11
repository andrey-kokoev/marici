"""Build the seven-cover power coefficients with symmetry on pinned types.

In a pool of m labelled positions, let O be one orbit of the remaining
symmetries. If r>0 positions use O, fix the type of the first such position
to one representative. The factor is binom(m,r)*|O|. Its stabilizer still
preserves all other pools. Once no useful symmetry remains, the native
loop enumerates multisets within each pool with their multinomial weights.
"""
from collections import Counter
import argparse
import csv
import hashlib
import os
from fractions import Fraction
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from math import comb, factorial
from ramsey_cover_union_mobius import degree_orderings, independent_masks, shapes


def plans(pools,group,chosen=(),weight=1):
    # Ignore pools of zero positions. Never split a small orbit at a loss.
    best=None
    if len(group)>1:
        for i,(m,p) in enumerate(pools):
            if len(p)<=m:continue
            seen=set()
            for x in p:
                if x in seen:continue
                o=tuple(sorted({g[x] for g in group})); seen.update(o)
                score=len(o)/min(m,1+(m-1)*len(o)/len(p))
                if score>1.8 and (best is None or score>best[0]):best=score,i,o
    if best is None:
        yield weight,chosen,pools
        return
    _,i,o=best; m,p=pools[i]; rest=tuple(x for x in p if x not in o)
    other=pools[:i]+pools[i+1:]; rep=o[0]
    if rest:yield from plans(other+((m,rest),),group,chosen,weight)
    stabilizer=tuple(g for g in group if g[rep]==rep)
    for r in range(1,m+1):
        if r<m and not rest:continue
        tail=other+(((r-1,o),) if r>1 else ())+(((m-r,rest),) if m>r else ())
        yield from plans(tail,stabilizer,chosen+(rep,),weight*comb(m,r)*len(o))


def jobs(k):
    for graph in shapes(k):
        types=independent_masks(graph)
        aut=tuple(tuple(sum(((x>>v)&1)<<i for i,v in enumerate(p)) for x in range(1<<k))
                  for p,h in degree_orderings(graph) if h==graph)
        unseen=set(range(1<<k)); allowed=sum(1<<t for t in types)
        while unseen:
            u=min(unseen); orbit={g[u] for g in aut};unseen-=orbit
            group=tuple(g for g in aut if g[u]==u)
            yield allowed,u,factorial(k)//len(group),group,types


def payload(k,job):
    a,u,marks,g,types=job
    p=tuple(t for t in types if t&u)
    yield f'job {k} {u} {a}\n'
    for j in range(u.bit_count()+1):
        for wt,prefix,pools in plans(((j,p),) if j else (),g):
            line=[str(wt*marks),','.join(map(str,prefix)) or '-']
            line.extend(f'{m}:'+','.join(map(str,p)) for m,p in pools)
            yield ' '.join(line)+'\n'


def build(k,work,workers):
    from ramsey_root_cover_power_basis import RootBasis
    src=Path(__file__).with_name('ramsey_seven_cover_kernel.rs')
    digest=hashlib.sha256(src.read_bytes()+Path(__file__).read_bytes()).hexdigest()[:16]
    work=work/f'k{k}-{digest}';work.mkdir(parents=True,exist_ok=True)
    exe=work/('kernel.exe' if os.name=='nt' else 'kernel')
    subprocess.run(['rustc','--edition=2021','-O','-C','target-cpu=native','-C','overflow-checks=yes',src,'-o',exe],check=True)
    def run(job):
        a,u,marks,g,ts=job
        path=work/f'{a:x}-{u}.txt'
        if not path.exists():
            data=''.join(payload(k,job))
            text=subprocess.check_output([exe],input=data,text=True)
            tmp=path.with_suffix('.part');tmp.write_text(text);tmp.replace(path)
        return path
    inside,outside=Counter(),Counter()
    alljobs=list(jobs(k));alljobs.sort(key=lambda x:comb(len(x[4])+x[1].bit_count()-1,x[1].bit_count())/len(x[3]),reverse=True)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for path in pool.map(run,alljobs):
            for line in path.read_text().splitlines():
                ty,j,a,b,e,scale,w=map(int,line.split())
                if ty==0:inside[j,a,b,e]+=Fraction(w,scale*k)
                else:outside[j,a,e]+=Fraction(w,scale*(j+1 if ty==2 else 1))
    return RootBasis(k,None,{key:c for key,c in inside.items() if c},
                     {key:c for key,c in outside.items() if c})


def build_seven():
    with TemporaryDirectory() as temp:
        return build(7,Path(temp),min(12,os.cpu_count() or 1))


def main():
    from ramsey_root_cover_power_basis import audit,load_bases
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cover',type=int,choices=range(1,8),default=7)
    parser.add_argument('--work',type=Path,help='Keep completed union sums for restart')
    parser.add_argument('--workers',type=int,default=min(12,os.cpu_count() or 1))
    parser.add_argument('--csv',action='store_true',help='Emit this cover only, without a header')
    args=parser.parse_args()
    with TemporaryDirectory() as temp:
        b=build(args.cover,(args.work or Path(temp)).resolve(),args.workers)
    audit({b.k:b})
    if b.k<=6:assert b==load_bases()[b.k]
    if args.csv:
        out=csv.writer(sys.stdout,lineterminator='\n')
        for fields,c in sorted(b.inside.items()):out.writerow((b.k,'inside',*fields,c))
        for (j,h,d),c in sorted(b.outside.items()):out.writerow((b.k,'outside',j,h,0,d,c))
    else:print(f'k={b.k}: {len(b.inside)} inside, {len(b.outside)} outside terms')


if __name__=='__main__':
    main()
