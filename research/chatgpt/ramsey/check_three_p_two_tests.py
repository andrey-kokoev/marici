"""The other three-hit branch: y misses 7 and hits 12, three hit p.
Three hits at y as well are impossible at 23 (check_paired_caps.py).
Name those hitting y first, those hitting p next, then the rest.
"""
from check_double_cap_neutrals import matrix,base
from check_three_y_two_tests import proof


def certificate(y):
    f=matrix(base()[0]);f[7,14]=False;assert f[12,14]
    for j in range(15,23):f[14,j]=j<15+y;f[13,j]=15+y<=j<18+y
    ordered=[j for j in range(15,22) if j not in (14+y,17+y)]
    pairs=[] if y else [((7,15,16),(14,15,i,j)) for i,j in [(18,21),(19,22),(18,22)]]
    return proof(f,ordered,pairs,{13,14})

if __name__=='__main__':
    for y in (0,1,2):print('y hits',y,'RUP additions',certificate(y),flush=True)
