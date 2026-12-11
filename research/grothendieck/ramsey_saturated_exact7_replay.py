"""Replay the d=a=7 column using the one-arm rule on smaller sources.

Compile ramsey_r37_orbit_prefix.rs and ramsey_saturated_profile.rs with rustc -O.
Usage: python ramsey_saturated_exact7_replay.py SOURCE_EXE COUNTER_EXE [--max-outside 8] [--jobs 1]
The older ramsey_saturated_direct.rs can also supply COUNTER_EXE for comparisons.
No catalogue of finished graphs is used. Larger outside sizes can be slow.
"""
from argparse import ArgumentParser
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import check_output

from ramsey_fixed_outside_polynomials import finish_polynomial, load_basis
from ramsey_native_finish import graphs, independent_sets


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('counter',type=Path)
    parser.add_argument('--min-outside',type=int,default=0,choices=range(11))
    parser.add_argument('--max-outside',type=int,default=8,choices=range(11))
    parser.add_argument('--jobs',type=int,default=1)
    args=parser.parse_args()
    assert args.jobs>=1 and args.min_outside<=args.max_outside
    groups=defaultdict(list)
    for line in check_output([args.source.resolve(),str(args.max_outside),'7','--source-prefix']).splitlines():
        groups[line[0]-63].append(line)
    basis=load_basis()
    print('labels,alpha,b0,b1,b2,b3,b4,b5,b6,predicted',flush=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for m in range(args.min_outside,args.max_outside+1):
            # Spread the larger row alphabets across chunks.
            lines=sorted(groups[m],key=lambda line:len(independent_sets(next(graphs([line],m)))),reverse=True)
            def evaluate(chunk):
                out=check_output([args.counter.resolve(),'7',str(m)],input=b'\n'.join(chunk)+b'\n')
                L,a,*counts=map(int,out.strip().split(b','))
                assert (L,a)==(m+8,7) and sum(counts[:-1])==counts[-1]
                return counts
            chunks=[lines[j::args.jobs] for j in range(min(args.jobs,len(lines)))]
            counts=list(map(sum,zip(*pool.map(evaluate,chunks))))
            if m<=4:
                assert counts[-1]==finish_polynomial(basis,m,7)[7]
            print(','.join(map(str,[m+8,7,*counts])),flush=True)


if __name__=='__main__':
    main()
