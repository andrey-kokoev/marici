"""Usage: python3 ramsey_replacement_pc_summary.py executable histogram [...]."""
import array
from collections import Counter
import subprocess as sp
import sys

exe=sys.argv[1]
base=int(next(line.split()[0] for line in sp.check_output(['nm',exe],text=True).splitlines() if line.endswith(' __executable_start')),16)
for path in sys.argv[2:]:
    h=array.array('I'); h.frombytes(open(path,'rb').read()); rows=[(i,x) for i,x in enumerate(h[:-1]) if x]
    data=sp.check_output(['addr2line','-f','-e',exe],input=''.join(f'{base+i:x}\n' for i,x in rows),text=True).splitlines(); fn=Counter(); lines=Counter()
    for (_,x),name,loc in zip(rows,data[::2],data[1::2]):
        fn[name]+=x
        if 'ramsey_replacement_prune.c:' in loc:lines[loc.split(':')[-1].split()[0]]+=x
    fn['outside executable']+=h[-1];print(path,sum(h),fn.most_common(18),lines.most_common(18))
