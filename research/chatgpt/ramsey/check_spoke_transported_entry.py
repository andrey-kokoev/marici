"""Move the inherited marks by the unique lift on 13. Recompute each entry
and the downstream copy, without transporting rows into the writer. Compare
with transport only after each write. This tests equivariance, not a rule to
change the history marks."""
from check_spoke_turn_lift import maps,runs,C,U,turn
from check_flag_square_entry import entry_row
from check_source_boundary_write import append_rows,source_step
V=set(range(13));A=set(range(8));S=set(range(5));g=[r&V for r in runs[0][:13]];f,=[m for m in maps(g,g,[A]) if all(m[v]==turn[v] for v in A)];f.update({v:v for v in range(13,17)});img=lambda s:{f[i] for i in s};seed=S;edge=(0,1);ref=None;states=[]
for k in range(5):
    r,_=entry_row(g,seed,A,(3,5));H=source_step(append_rows(g,[r]),earlier=A);assert (edge[1] in H[16]);state=(tuple(sorted(seed)),edge,tuple(sorted(r)),tuple(sorted(H[16])));states.append(state)
    if ref is not None:assert H==[img(ref[next(i for i in f if f[i]==j)]) for j in range(17)]
    print(k,'seed',sorted(seed),'edge',edge,'entry on 8',sorted(r&A),'entry on 13',sorted(r),'pending meets fixed 1?',1 in H[16]);ref=H;seed=img(seed);edge=tuple(f[i] for i in edge)
assert len(set(states[:4]))==4 and states[4]==states[0]
