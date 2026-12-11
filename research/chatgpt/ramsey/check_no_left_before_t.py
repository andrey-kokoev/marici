"""Test each sign of Q/t(P) in the prefix strictly before T=t(R)."""
from check_no_left_reflected_matching import data,solver


def run():
    for i,(sites,t) in enumerate(data()):
        tag=''.join('+' if t[1,s]==1 else '-' for s in (10,11,14))
        stages=[]
        for last in (15,16):
            ns=[s for s in sites if s<=last];prefix={e:z for e,z in t.items() if set(e)<=set(ns)}
            sat,ids=solver(ns,prefix)
            with sat:
                states=''.join(c for c,b in [('+',1),('-',-1)] if sat.solve(assumptions=[b*ids[1,15]]));assert states
                if last==16:
                    w=16 if 16 in ns else 10
                    pair=ids[9,w]
                    joint=[p+q for p,a in [('+',1),('-',-1)] for q,b in [('+',1),('-',-1)] if sat.solve(assumptions=[a*ids[1,15],b*pair])]
                    assert '+-' not in joint and {s[0] for s in joint}==set(states)
            stages.append(states)
        assert stages[-1]==('+' if tag in ('++-','+--') else '+-')
        print(i,tag,*stages,joint)

if __name__=='__main__':run()
