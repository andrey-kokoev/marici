"""WSL/Linux supervisor for the full order-19 through order-21 target scans."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import signal
import shutil
from ramsey_replacement_extend_band import extend
import subprocess as sp
import tempfile
import time

CACHE = Path.home() / '.cache/ramsey-nauty'
SRC = Path(__file__).with_name('ramsey_replacement_prune.c').resolve()


def put(path, obj):
    tmp = path.with_suffix('.tmpjson')
    tmp.write_text(json.dumps(obj, indent=2) + '\n')
    tmp.replace(path)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tail(path):
    with path.open('rb') as f:
        f.seek(max(0, path.stat().st_size - 4096))
        return f.read().decode(errors='replace').splitlines()


def import_finished19(d):
    legacy = CACHE/'run19/full'
    for i in range(128):
        if not (legacy/f'd{i}').is_file(): continue
        log = (legacy/f'l{i}').read_text().splitlines()
        if (not log or log[0] != f'>A ./last19 -ctX-2x512d3D18 n=19 e=29-90 class={i}/128'
                or not log[-1].startswith('>Z ')):
            raise ValueError(f'Invalid completion log: shard {i}')
        old, dst = legacy/f'r{i}', d/f'{i}.pairs'
        if dst.exists():
            if digest(old)!=digest(dst): raise ValueError(f'Shard {i} mismatch')
        else:
            shutil.copyfile(old,d/f'{i}.importing'); (d/f'{i}.importing').replace(dst)
            shutil.copyfile(legacy/f'l{i}',d/f'{i}.log')


def prepare(dst, order, shards):
    if dst.exists():
        raise SystemExit(f'Already exists: {dst}')
    dst.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dst.parent) as td:
        work = Path(td) / 'run'; work.mkdir()
        flags='-ctd3X-2'
        if order==19:
            old=CACHE/'run19/b5'; cutoff=8145; flags+='x512'
            if (shards!=128 or digest(old)!='1dda3fe6a2bccecfb0144e4cad6fc89da8d82d8accaff801c6fd41e091714b68'
                    or digest(CACHE/'zgeng.o')!='61a2d2e4e57662243affeedc994ba6ca221c696df2f6f044e5392ba400eddb02'):
                raise ValueError('Order 19 must match the legacy shard plan')
            shutil.copyfile(old,work/'cert'); import_finished19(work)
        else:
            old = CACHE / 'run18/b4'; cutoff = 8000
            extend(old, work/'cert', order)
        inc = CACHE/'tools/usr/include'; lib = CACHE/'tools/usr/lib/x86_64-linux-gnu/libnautyW1.a'
        sp.run(['gcc','-O3',*(['-march=native'] if order==19 else []),'-DWORDSIZE=32','-DMAXN=32',f'-DORDER={order}',
                '-DSEARCH_PROGRESS', *(f'-I{inc/p}' for p in ('.','nauty','x86_64-linux-gnu','x86_64-linux-gnu/nauty')),
                SRC,CACHE/'zgeng.o',lib,'-lm','-o',work/'scan'], check=True)
        put(work/'plan.json', dict(order=order, shards=shards, cutoff=cutoff,
            flags=flags, cert=digest(work/'cert'), scan=digest(work/'scan'),
            source=digest(SRC), base=digest(old)))
        work.rename(dst)


def run(d, jobs):
    plan = json.loads((d/'plan.json').read_text()); total = plan['shards']
    lock = (d/'lock').open('a'); fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    for key in ('scan','cert'):
        if digest(d/key) != plan[key]: raise ValueError(f'Changed {key}')
    if plan['order']==19:
        # A paused process still owns unfinished work; do not duplicate it.
        for p in Path('/proc').glob('[0-9]*/comm'):
            try: name=p.read_text().strip()
            except (FileNotFoundError,ProcessLookupError): continue
            if name=='last19': raise SystemExit('Legacy order-19 workers exist. Finish the handoff first.')
        import_finished19(d)
    todo = [i for i in range(total) if not (d/f'{i}.pairs').exists()]; todo.reverse()
    live = {}; env = dict(os.environ, CERT=str(d/'cert'))
    for v in ('HIGH_ONLY','REMOVED'): env.pop(v, None)
    def report(stage, **extra):
        put(d/'status.json',dict(stage=stage, time=int(time.time()), done=total-len(todo)-len(live),
            total=total, active={i:p.pid for i,p in live.items()}, **extra))
    def stop(*_): raise KeyboardInterrupt
    signal.signal(signal.SIGTERM,stop)
    try:
        while todo or live:
            while todo and len(live)<jobs:
                i=todo.pop()
                with (d/f'{i}.part').open('wb') as out, (d/f'{i}.log').open('wb') as log:
                    live[i]=sp.Popen([d/'scan',plan['flags'],str(plan['order']),f'{i}/{total}'],
                        env=env,stdout=out,stderr=log,pass_fds=(lock.fileno(),))
            for i,p in list(live.items()):
                rc=p.poll()
                if rc is None: continue
                if rc or not any(l.startswith('>Z ') for l in tail(d/f'{i}.log')):
                    raise RuntimeError(f'Shard {i}: exit {rc}; see {i}.log')
                (d/f'{i}.part').replace(d/f'{i}.pairs'); del live[i]
            report('enumerating')
            if live: time.sleep(5)
        report('merging')
        with (d/'targets.part').open('wb') as out:
            sp.run(['sort','-u',*(d/f'{i}.pairs' for i in range(total))],stdout=out,
                   env=dict(os.environ,LC_ALL='C'),check=True)
        (d/'targets.part').replace(d/'targets'); report('targets ready; witness check pending')
    except BaseException as e:
        for p in live.values():
            if p.poll() is None: p.terminate()
        for p in live.values(): p.wait()
        report('interrupted or failed',error=repr(e)); raise


def status(d):
    if not (d/'status.json').exists(): print('Prepared; no supervisor report yet.'); return
    s=json.loads((d/'status.json').read_text()); age=int(time.time())-s['time']
    print(f"{s['stage']}; {s['done']}/{s['total']} shards complete; report age {age}s")
    if 'error' in s: print(s['error'])
    if s['stage']=='finishing legacy shards':
        if age>30: print('WARNING: handoff report is stale')
        for i,pid in s['active'].items(): print(f"shard {i} pid {pid}: CPU seconds {s['cpu_seconds'][i]}")
    if s['stage']=='enumerating' and age>30: print('WARNING: supervisor report is stale')
    if s['stage']!='enumerating': return
    for i,pid in s['active'].items():
        lines=tail(d/f'{i}.log'); line=next((l for l in reversed(lines) if l.startswith('progress ')),None)
        if line:
            secs=int(time.time())-int(line.split()[1].split('=')[1]); msg=f'{line}; sample age {secs}s'
            if secs>120: msg+='; CHECK: no recent search sample'
        else: msg='waiting for first search sample'
        print(f'shard {i} pid {pid}: {msg}')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('action',choices=['prepare','run','status'])
    p.add_argument('order',type=int,choices=[19,20,21]); p.add_argument('--jobs',type=int,default=2)
    p.add_argument('--shards',type=int); p.add_argument('--dir',type=Path)
    a=p.parse_args(); d=(a.dir or CACHE/f'full-watch-{a.order}').resolve()
    if a.shards is None: a.shards=128 if a.order==19 else 256
    if not 1<=a.jobs<=32 or not 1<=a.shards<=4096: p.error('Invalid job or shard count')
    if a.action=='prepare': prepare(d,a.order,a.shards); print(f'Prepared {d}')
    elif a.action=='run': run(d,a.jobs)
    else: status(d)
