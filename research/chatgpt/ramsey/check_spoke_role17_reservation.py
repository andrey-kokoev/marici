"""Restrict a prospective row to copies of old columns ON F ONLY. Use the
marked finish chart to identify roles; compare every old column as a control.
L and all compatibility bits are reproduced by the full parent-language audit."""
from check_spoke_partner_languages import g,F,L,I,X,Y,lang,S,resp,star,foot
from check_finish_seat_necessity import parent,select
c=select(parent((3,5)));old,later=c.copies;assert old<8<=later
for u in range(28):
    bits=sum(1<<I[r] for r in L if r&F==g[u]&F);active={x for x in X if lang(x)&bits};scores=[sum(bool(bits&w) for w in R.values()) for D,R in sorted(resp.items())];
    if bits:print('source',u,'old row count',bits.bit_count(),'compatible with first rows',len(active),'full by companion',scores)
    if u==later:
        assert all(r&F==g[u]&F for r in foot)
        print('later copy before first-row choice: #compatible Y by mask',[sum(bool(lang(y)&bits) for y in ys) for D,ys in sorted(S.items())]);print('X with full pairwise overlap by mask',[sum(any(bool(lang(y)&lang(x)&bits) for y in ys) for x in X) for _,ys in sorted(S.items())]);
