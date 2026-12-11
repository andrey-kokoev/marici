"""Invert crossOK for a fixed 13-core and equivariant C4 block. No seed trials."""
from itertools import combinations
from check_source_seed_selectors import orbits,check


def red(u,v):return (u-v)%13 in (1,5,8,12)

def unit_fill(clauses,units):
    facts=set(units);trace=[]
    while True:
        changed=False
        for c in clauses:
            if c&facts:continue
            left={x for x in c if -x not in facts}
            if not left:raise ValueError('contradiction')
            if len(left)==1:
                x=left.pop();facts.add(x);trace.append((sorted(c),x));changed=True
        if not changed:return facts,trace

def main():
    # Positive literal i = take the + representative of the first antipodal
    # pair in orbit i (at coverage stage, include its negative as well).
    choices=[o[:2] for o in orbits];lit={}
    for j,(a,b) in enumerate(choices,1):
        for l,v in [(j,a),(-j,b)]:lit[v]=lit[13-v]=l
    cover=[]
    for q in combinations(range(13),4):
        if any(red(u,v) for u,v in combinations(q,2)):continue
        c={lit[v] for v in q if v}
        if not any(-x in c for x in c):cover.append(c)
    # A global quarter-turn exchanges the two antipodal pairs in every orbit.
    facts,tr=unit_fill(cover,[1]);print('coverage deductions',tr,facts);assert len(facts)==3
    reps=[o[0] if j in facts else o[1] for j,o in enumerate(choices,1)]
    # Now positive i means keep +reps[i-1], negative means keep its reflection.
    orient=[]
    for i,j in combinations(range(1,4),2):
        for a in [-1,1]:
            for b in [-1,1]:
                if red(a*reps[i-1],b*reps[j-1]):orient.append({-a*i,-b*j})
    facts,tr=unit_fill(orient,[1]);print('orientation deductions',tr,facts);assert len(facts)==3
    seed=tuple((v if i in facts else -v)%13 for i,v in enumerate(reps,1));print('seed',seed,'(triangles, alpha)',check(seed));assert check(seed)==(0,5)
if __name__=='__main__':main()
