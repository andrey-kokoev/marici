"""Choose each mate footprint on the 14 alone, then call the unchanged internal writer."""
from itertools import combinations as K, product
from check_cross_route_return import initial_pair,two_arm_step,run
from check_source_boundary_write import pivot
from ramsey_batch_links import wire_footprints

def trial():
    p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));V=set(range(14));g=[{j for j in V if i!=j and m[tuple(sorted((i,j)))]} for i in range(14)];p=pivot(g);H=V-{p}-g[p];original=[{i for i in V if m[i,j]} for j in (14,15,16)];best=[]
    for j in (1,2):
        legal=[]
        for k in range(len(H)+1):
            for q in K(sorted(H),k):
                row=(original[j]-H)|set(q)
                if any(all(m[e]==b for e in K(c,2)) for n,b,S in [(3,True,row),(4,False,V-row)] for c in K(sorted(S),n)):continue
                legal.append(row)
        top=max(len(r&H) for r in legal);best.append([r for r in legal if len(r&H)==top]);print(j+14,'legal',len(legal),'max exterior',[sorted(r&H) for r in best[-1]])
    for a,b in product(*best):
        rows=[original[0],a,b];
        try:h,tr=wire_footprints(g,rows,(4,5))
        except ValueError as e:print('writer fails:',e);continue
        print('new edges',[(i,j,j in h[i]) for i,j in K(range(14,17),2)]);yield h
if __name__=='__main__':list(trial())
