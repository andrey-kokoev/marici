"""At an exhausted marked source try the same entry test with each sign.
Read the current clique sizes. Do not give the writer a destination pair."""
from check_shared_eight_fixed_pole import (combinations,homogeneous,put,sizes,legal_rows,pole,
    orbit_extensions,complete,step,initial_pair,two_arm_step,shared_square)
from check_flag_square_entry import entry_row


def candidates(g,seed,eight,bounds):
    V=set(range(len(g)))
    for sign in (True,False):
        D=g if sign else [V-{v}-r for v,r in enumerate(g)]
        # Each largest old clique of the other sign must meet a D contact.
        k=bounds[int(sign)]
        todo=[set(q) for q in combinations(V,k) if homogeneous(D,q,False)]
        contacts=set(); counts=[]
        for W in (seed,eight-seed):
            touched=[q for q in todo if q&W]
            units=set().union(*(q&W for q in touched if len(q&W)==1))
            contacts|=units
            if not all(q&units for q in touched): break
            todo=[q for q in todo if not q&W];counts.append(len(units))
        else:
            extras=set()
            for v in V-eight:
                ts=D[v]&(eight-seed)
                if len(ts)!=1: continue
                t,=ts
                if any(b in D[a] for a in (seed&D[v])-D[t] for b in (seed&D[t])-D[v]):
                    extras.add(v)
            contacts|=extras
            missed=sum(not(q&contacts) for q in todo)
            yield sign,(contacts if sign else V-contacts),counts,len(extras),missed


def exhausted_entry(g,seed,eight):
    bounds=sizes(g);assert next(legal_rows(g,bounds),None) is None
    trials=list(candidates(g,seed,eight,bounds)); win,=[t for t in trials if not t[-1]]
    return win,trials


def audit():
    p,_=two_arm_step(initial_pair()); g,C,U=shared_square(p,(0,1));seed=set(range(5));eight=set(range(8))
    orbits=(C,U,tuple(range(8,12)));rot={o[i]:o[(i+1)%4] for o in orbits for i in range(4)};rot[12]=12
    for r,gain in step(g,C,U,0):
        if sum(gain)!=1: continue
        h,_=complete(put(g,r),C,U);bounds=sizes(h);f,rows,_=pole(h,orbits)
        extensions=orbit_extensions(f,rows,rot,bounds)
        if extensions: (f,_,_),=extensions
        (sign,row,_,_,_),trials=exhausted_entry(f,seed,eight)
        assert sizes(put(f,row))==(3,4)
        prev=tuple(n+1 for n in bounds)
        assert row==entry_row(f,seed,eight,prev,(4,5))[0]
        print(len(f),'(sign, uncovered)',[(s,n) for s,_,_,_,n in trials],
              'first contacts',sorted(row),'new order',len(f)+1)

if __name__=='__main__': audit()
