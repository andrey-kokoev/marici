"""Certificates for the 14/16 edit, on the old spoke parent."""
from check_spoke_five_release_records import enum,run,K
V=set(range(28));g=run((3,5),False);F=set.intersection(*g[24:]);R=g[11]&F;X=[x for x in enum(g,F,6,[]) if 12 not in x and 11 not in x and (16 not in x or x&{5,8})]; L=enum(g,set(),0,[]);A={11,17,19,24};Z0=R|A
mono=lambda t,b:all((j in g[i])==b for i,j in K(t,2))
# Propagate from the common part of the 11 reservation. Leave 14,21,22 free.
P=R-{14,21,22};M=F-R
for v,t,b in [(11,(0,2,5),False),*((v,(4,11,15),True) for v in (25,26,27)),(24,(25,26,27),False)]:
    assert set(t)<=(P if b else M) and mono((*t,v),b)
    (M if b else P).add(v)
assert all({6,24}<=x and not x&{25,26,27} and ((14 in x)==(5 not in x)) for x in X)
assert mono((6,14,24),True) and mono((0,2,14,16),False)
for name,G,T in [('miss5 vs meet14',[x for x in X if 5 not in x],[z for z in L if z&F in (R,R-{21})]),('meet5 vs minus14',[x for x in X if 5 in x],[z for z in L if z&F==R-{14}])]:
 print(name,len(G),len(T));
 for b in (False,True):
    bs=[{t for t in K(sorted((x&z) if b else V-(x|z)),3) if mono(t,b)} for x in G for z in T];print(b,'uniform',set.intersection(*bs),'empty',sum(not B for B in bs))
for z in (Z0-{14},Z0|{16},(Z0-{14})|{16}):
 print('delta',sorted(z^Z0));
 for b in (False,True):print(b,[q for q in K(sorted(z if b else V-z),4) if mono(q,b)])
print('forced by reduced footprint alone:');T=[z for z in L if z&F==R-{14}];print(sorted(set.intersection(*map(set,T))-F));m=(F-R)|{14};print('16 second triples in misses of footprint',[q for q in K(sorted(m-g[16]),3) if mono(q,False)])
