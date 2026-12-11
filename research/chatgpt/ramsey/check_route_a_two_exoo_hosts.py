"""Count induced copies in the two labeled Exoo completions, not their complements.
Uses catalog_marked_embeddings binary (argv[1]); retain host IDs 0 and 2.
"""
import subprocess,sys,tempfile
from pathlib import Path
from collections import Counter
from check_window_chain_45 import hit
from check_mate_batch_symmetry import A,orig,g,wire_footprints

def graph6(flip):
    bits=[int(hit(i,j))^(flip and (i,j)==(32,33)) for j in range(2,43) for i in range(1,j)];bits+= [0]*(-len(bits)%6)
    return 'i'+''.join(chr(63+sum(v<<(5-n) for n,v in enumerate(bits[k:k+6]))) for k in range(0,len(bits),6))
orig17,_=wire_footprints(g,orig,(4,5));rep=[s.copy() for s in A];rep[1].remove(16);rep[16].remove(1)
from check_cross_route_return import initial_pair,two_arm_step,run
pentagon,_=two_arm_step(initial_pair());_,diagonal,_=run(pentagon,(0,1),(4,4))
# Orders 9--16 are restrictions inside the diagonal batch, not separate calls.
diag_tests=[(f'diagonal {k}',[{j for j in range(k) if i!=j and diagonal[tuple(sorted((i,j)))]} for i in range(k)]) for k in range(8,25)]
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'two.g6';path.write_text(graph6(False)+'\n'+graph6(True)+'\n');
    for name,G in [(f'original {k}',[s&set(range(k)) for s in orig17[:k]]) for k in range(14,18)]+[('batch A',A),('repaired A',rep)]+diag_tests:
        data=' '.join(str(sum(1<<i for i in s)) for s in G);r=subprocess.run([sys.argv[1],str(path)],input=data,text=True,capture_output=True,check=True);ids=Counter(int(l.split()[0]) for l in r.stdout.splitlines());print(name,'Exoo / bit reversed:',ids[0],ids[2]);
