"""Evaluate d=6 cells from smaller graph6 sources (no finished-graph input).

Compile ramsey_saturated_profile.rs with rustc -O. Then run
  python ramsey_d6_replay.py COUNTER_EXE m a --jobs 8 < sources.g6
Use a=6 with complete alpha<=5 sources, or a=7 with complete alpha<=6
sources. At a=7 both exact coefficients are returned. Optionally retain
completed chunks in --checkpoint-dir. The output is one row for the renderer.
"""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys

from ramsey_native_finish import graphs, independent_sets


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('counter',type=Path)
    parser.add_argument('outside',type=int,choices=range(12))
    parser.add_argument('alpha',type=int,choices=(6,7))
    parser.add_argument('--jobs',type=int,default=1)
    parser.add_argument('--chunk-size',type=int,default=16)
    parser.add_argument('--checkpoint-dir',type=Path)
    args=parser.parse_args()
    m,a=args.outside,args.alpha
    counter=args.counter.resolve()
    assert args.chunk_size>0 and args.jobs>0
    cmd=[counter,'6',str(m),str(a)]+(['--both'] if a==7 else [])
    lines=sys.stdin.buffer.read().splitlines()
    assert lines and len(set(lines))==len(lines)
    # Put the larger row alphabets first. Stable order gives reusable chunks.
    lines.sort(key=lambda line:(-len(independent_sets(next(graphs([line],m)))),line))
    chunks=[lines[i:i+args.chunk_size] for i in range(0,len(lines),args.chunk_size)]
    checkpoint=args.checkpoint_dir
    if checkpoint is not None:
        checkpoint.mkdir(parents=True,exist_ok=True)
        salt=sha256(counter.read_bytes()).digest()+f'{m}:{a}:'.encode()

    def checked(data):
        rows=[]
        for line in data.splitlines():
            L,k,*counts,total=map(int,line.split(b','))
            assert L==m+7 and sum(counts)==total and len(counts)==7
            rows.append((k,total))
        assert [k for k,_ in rows]==list(range(6,a+1))
        return [value for _,value in rows]

    def evaluate(chunk):
        data=b'\n'.join(chunk)+b'\n'
        path=checkpoint/(sha256(salt+data).hexdigest()+'.csv') if checkpoint is not None else None
        if path is not None and path.exists():
            return checked(path.read_bytes())
        out=check_output(cmd,input=data)
        result=checked(out)
        if path is not None:
            tmp=path.with_suffix('.tmp')
            tmp.write_bytes(out)
            tmp.replace(path)
        return result

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        sums=list(map(sum,zip(*pool.map(evaluate,chunks))))
    print(f'{m+7},{sums[0]},'+(str(sums[1]) if a==7 else ''))


if __name__=='__main__':
    main()
