"""Split first appearances by the smallest possible side of a component cut.
Requires python-igraph. Products use positive pairs; zero is added separately.
"""
from ramsey_cover_diagonal_eleven import extend,counts_after_deletion,independent_masks


def cut_size(g):
    left=(1<<len(g))-1;sizes=[]
    while left:
        todo=left&-left;size=0
        while todo:
            bit=todo&-todo;todo^=bit;left^=bit;size+=1
            todo|=g[bit.bit_length()-1]&left
        sizes.append(size)
    return min(sizes) if len(sizes)>1 else 0


def main():
    levels=[];seen=set();first_a=set()
    for n in range(11):
        if n==0:level={():1}
        else:level=extend(level)
        bins=[set() for _ in range(n//2+1)]
        leaf=set();art=set();twins=set();deg2=set()
        for g in level:
            i=counts_after_deletion(g);a=i[0];cut=cut_size(g)
            pairs={(a,i[p]) for p in independent_masks(g)}
            bins[cut].update(pairs)
            if not cut and any(row.bit_count()==1 for row in g):leaf.update(pairs)
            elif not cut and n>=2:
                if len(set(g))<n:twins.update(pairs)
                if any(row.bit_count()==2 for row in g):deg2.update(pairs)
                if n!=10:continue
                # A deleted vertex is an extra singleton in this bit layout.
                # Flood the remaining vertices instead of renumbering them.
                for v in range(n):
                    allowed=((1<<n)-1)^(1<<v);todo=allowed&-allowed;seen_v=0
                    while todo:
                        bit=todo&-todo;seen_v|=bit
                        todo=(todo^bit)|(g[bit.bit_length()-1]&allowed&~seen_v)
                    if seen_v!=allowed:art.update(pairs);break
        total=set.union(*bins);fresh=total-seen
        # Independent derivation: every disjoint union multiplies both counts.
        remaining=fresh.copy();counts=[];totals={a for a,b in total};new_a=totals-first_a;rem_a=new_a.copy();ac=[]
        for h in range(1,n//2+1):
            prod={(a*c,b*d) for a,b in levels[h] for c,d in levels[n-h]}
            take=remaining&prod;assert take==remaining&bins[h]
            counts.append(len(take));remaining-=take
            aa={a for a,b in prod}&rem_a;ac.append(len(aa));rem_a-=aa
        assert remaining<=bins[0] and rem_a<={a for a,b in bins[0]}
        print('n',n,'new totals',len(new_a),ac,'connected required',len(rem_a),'; positive pairs',len(fresh),counts,'connected required',len(remaining),flush=True)
        if n>=2:print('order',n,'not from union, leaf or twins:',len(remaining-leaf-twins),'; also excluding degree two:',sorted(remaining-leaf-twins-deg2))
        if n==10:
            # A marginal test: a and b can separately factor without one
            # compatible pair of component signatures. In particular any
            # first value that already occurred cannot alone force birth.
            print('connected-only positive pairs with old a:',sum(a in first_a for a,b in remaining))
            print('new totals requiring connected graph:',sorted(rem_a))
            print('new positive pairs with b=a:',sum(a==b for a,b in fresh))
            print('of connected-required: leaf possible / no leaf:',len(remaining&leaf),len(remaining-leaf))
            leaf_a={a for a,b in leaf};print('totals: leaf possible / no leaf:',len(rem_a&leaf_a), sorted(rem_a-leaf_a))
            hard=remaining-leaf
            print('178 residuals by availability of (cut, twins, degree two):')
            from collections import Counter
            print(sorted(Counter((p in art,p in twins,p in deg2) for p in hard).items()))
            print('no cut/twin/degree-two:',sorted(hard-art-twins-deg2))
        levels.append(total);seen|=total;first_a|=totals


if __name__=='__main__':main()
