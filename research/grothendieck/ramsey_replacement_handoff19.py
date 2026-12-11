"""One-time WSL handoff from the stopped order-19 xargs tree to the watched run."""
import fcntl
import os
from pathlib import Path
import signal
import time
from ramsey_replacement_watch import CACHE, import_finished19, put, run


def children(pid):
    return list(map(int,Path(f'/proc/{pid}/task/{pid}/children').read_text().split()))


def stopped(pid,name):
    p=Path(f'/proc/{pid}'); stat=(p/'stat').read_text().split()
    if stat[1:3]!=[f'({name})','T'] or (p/'cwd').resolve()!=CACHE:
        raise RuntimeError(f'Unexpected process {pid}: {stat[:4]}')
    return os.pidfd_open(pid)


def main():
    d=CACHE/'full-watch-19'; legacy=CACHE/'run19/full'
    lock=(d/'lock').open('a'); fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    root=int((legacy/'pid').read_text()); rootfd=stopped(root,'bash')
    (x,)=children(root); xfd=stopped(x,'xargs'); workers={}
    for sh in children(x):
        shfd=stopped(sh,'bash'); (p,)=children(sh); fd=stopped(p,'last19')
        args=Path(f'/proc/{p}/cmdline').read_bytes().rstrip(b'\0').split(b'\0'); i=int(args[-1].split(b'/')[0]);
        if args!=[b'./last19',b'-ctd3X-2x512',b'19',f'{i}/128'.encode()] or not 0<=i<128 or i in workers:
            raise ValueError(args)
        workers[i]=(p,fd,shfd)
    if not workers: raise RuntimeError('No in-flight work')
    put(d/'handoff.json',dict(old_dispatcher=root,old_xargs=x,workers={i:v[0] for i,v in workers.items()}))
    for _,fd,shfd in workers.values():
        signal.pidfd_send_signal(shfd,signal.SIGCONT); signal.pidfd_send_signal(fd,signal.SIGCONT)
    # xargs and its launcher stay stopped: the original wrappers still write d<i>
    # on success, but no additional legacy worker can start.
    while True:
        import_finished19(d); live={}; cpu={}
        for i,(pid,_,_) in workers.items():
            if (d/f'{i}.pairs').exists(): continue
            try: st=Path(f'/proc/{pid}/stat').read_text().split()
            except FileNotFoundError: continue
            if st[1]=='(last19)' and st[2]!='Z':
                live[i]=pid; cpu[i]=round((int(st[13])+int(st[14]))/os.sysconf('SC_CLK_TCK'),1)
        put(d/'status.json',dict(stage='finishing legacy shards',time=int(time.time()),done=len(list(d.glob('*.pairs'))),total=128,active=live,cpu_seconds=cpu))
        if not live and all(not children(sh) for sh in children(x)):
            # Wait for wrappers to finish writing markers. A failed shard without
            # a completion marker will be retried by the watched runner.
            if all(Path(f'/proc/{sh}/stat').read_text().split()[2]=='Z' for sh in children(x)):break
        time.sleep(5)
    import_finished19(d)
    # Only the verified stopped dispatchers remain. Never wake xargs to dispatch.
    for fd in (rootfd,xfd):signal.pidfd_send_signal(fd,signal.SIGKILL)
    lock.close(); run(d,len(workers))


if __name__=='__main__':main()
