"""Can existing recognizers select an action without a stage counter?
At each true [4,5] writer boundary, plus the spoke midbatch 16 and each
terminal graph, independently try all four documented subwriters. Entry
requires a legal source at its declared old target. Do not use the expected
next order or a catalogue to admit a candidate. Replay is only a control."""
from itertools import combinations as K
from check_marked_round_trip import initial_pair,two_arm_step,shared_square,spoke_layer,complementing_turn,entry_row,append_rows,source_step,marks,prepare,write_batch
from check_pivot_reservation_write import charts

def actions(g,via):
    ans={}
    def attempt(name,fn):
        try:ans[name]=fn()
        except (AssertionError,ValueError):pass
    if all(any((j in g[i])!=b for i,j in K(q,2)) for k,b in zip(via,(True,False)) for q in K(range(len(g)),k)):
        attempt('entry',lambda:append_rows(g,[entry_row(g,set(range(5)),set(range(8)),via)[0]]))
    attempt('boundary',lambda:source_step(g,earlier=set(range(8))))
    if len(list(marks(g)))==1:attempt('prepare',lambda:append_rows(g,[prepare(g)[1]]))
    def finish():
        _,m,_=write_batch(g);V=range(1+max(j for _,j in m));return [{j for j in V if i!=j and m[tuple(sorted((i,j)))]} for i in V]
    if len(list(charts(g)))==1:attempt('finish',finish)
    return ans

def trial(via):
    p,_=two_arm_step(initial_pair());g,C,U=shared_square(p,(0,1));g=spoke_layer(g,C,U) if via==(3,5) else complementing_turn(g,C,U)[0];i=0
    while True:
        a=actions(g,via);print(via,len(g),{k:len(h) for k,h in a.items()});
        if len(a)!=1:break
        new=next(iter(a.values()));assert len(new)>len(g)
        if len(g)==14 and len(new)==17:
            mid=[r&set(range(16)) for r in new[:16]];print('midbatch 16',list(actions(mid,via)))
        g=new;i+=1;assert i<12
    return g
if __name__=='__main__':
    from check_marked_round_trip import round_trip
    for via in [(3,5),(4,4)]:
        h=trial(via);assert h==round_trip(via,return_states=True)[2]
