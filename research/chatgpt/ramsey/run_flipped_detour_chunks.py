"""Resume deterministic full/differential scans. Args: embedding binary,
deletions, full-count, diff-count, workers, chunk-size, checkpoint, [job limit].
Workers never write the checkpoint. A failed chunk stays pending on restart.
"""
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
from pathlib import Path


def lock(file):
    if os.name == 'nt':
        import msvcrt
        file.seek(0)
        msvcrt.locking(file.fileno(), msvcrt.LK_NBLCK, 1)
    else:
        import fcntl
        fcntl.flock(file, fcntl.LOCK_EX | fcntl.LOCK_NB)


def main():
    exe = Path(sys.argv[1]).resolve(strict=True)
    d, n0, n2, workers, size = map(int, sys.argv[2:7])
    log = Path(sys.argv[7]).resolve()
    limit = int(sys.argv[8]) if len(sys.argv)>8 else None
    totals = {0:n0, 2:n2}
    jobs = [(e,i,min(size,n-i)) for e,n in totals.items() for i in range(0,n,size)]
    def tail(job):
        e,i,k = job
        return f'excluded {k} in interval starting {i} of {totals[e]}'
    def record(job):
        return ' '.join(map(str,job))+' '+tail(job)
    def work(job):
        e,i,k = job
        args = [sys.executable,'-Bu',str(Path(__file__).with_name('check_flipped_22_gated_detour.py')),str(exe),str(d),str(e),str(i),str(k)]+(['diff'] if e else [])
        for attempt in range(1,4):
            try:
                p = subprocess.run(args,capture_output=True,text=True,errors='replace',timeout=3600)
            except (OSError,subprocess.TimeoutExpired) as exc:
                detail = str(exc)
            else:
                if 'WITNESS host' in p.stdout:
                    return 'witness',p.stdout
                if not p.returncode and p.stdout.splitlines()[-1:]==[tail(job)]:
                    return 'ok',record(job)
                detail = f'exit {p.returncode}; stdout: {p.stdout[-2000:]}; stderr: {p.stderr[-4000:]}'
            print(f'job {job} attempt {attempt}: {detail}',flush=True)
            if attempt<3:time.sleep(5*attempt)
        return 'failed',str(job)
    with log.with_suffix('.lock').open('a+b') as guard:
        lock(guard)
        log.touch(exist_ok=True)
        lines=log.read_text().splitlines();valid={record(j):j for j in jobs}
        if any(line not in valid for line in lines) or len(lines)!=len(set(lines)):
            raise ValueError('Invalid or duplicate checkpoint entry; checkpoint not changed')
        done={valid[line] for line in lines};todo=iter([j for j in jobs if j not in done][:limit]);failed=[];witness=False
        print(f'start pid={os.getpid()} python={sys.executable} workers={workers} excluded={sum(j[2] for j in done)}',flush=True)
        with log.open('a') as f,ThreadPoolExecutor(max_workers=workers) as pool:
            active=set()
            while True:
                while len(active)<workers and not witness:
                    j=next(todo,None)
                    if j is None:break
                    active.add(pool.submit(work,j))
                if not active:break
                finished,active=wait(active,return_when=FIRST_COMPLETED)
                for future in finished:
                    status,msg=future.result();print(status,msg,flush=True)
                    if status=='ok':
                        print(msg,file=f,flush=True);os.fsync(f.fileno())
                    elif status=='witness':witness=True
                    else:failed.append(msg)
        print(f'end witness={witness} failed={failed}',flush=True)
        return int(bool(failed))
if __name__=='__main__':sys.exit(main())
