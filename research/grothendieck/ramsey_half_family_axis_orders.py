"""Compare exact axis orders for the relation-batch checker.

The live-state score counts entries in the old and new state maps together.
It does not count the lattice-operation caches or measure bytes.
"""
from itertools import permutations

from ramsey_half_family_primary_batches import half_orders, predict_axis_order, primary_axes, unit_axes
from ramsey_half_family_relation_batches import relation_signatures


def compare_orders(n,p=2,r=4):
    axes = primary_axes(n,p,unit_axes(n))
    orders = sorted({q for layer in half_orders(n) for q in layer})
    baseline,_ = relation_signatures(n,p,axes,orders,r)
    rows = []
    for axes_order in permutations(axes):
        weights,states = relation_signatures(n,p,axes_order,orders,r)
        assert weights==baseline
        live = max(a+b for a,b in zip([1]+states,states))
        rows.append((live,max(states),sum(states),axes_order,states))
    predicted = tuple(predict_axis_order(axes))
    return rows[0],min(rows),next(row for row in rows if row[3]==predicted)


if __name__=='__main__':
    samples = {
        4: (40,48,80,96,120,160,192,240,288,320,360,480),
        2: (144,200,336,400,504,560,600,672,840,960),
    }
    for r,labels in samples.items():
        for n in labels:
            default,best,predicted = compare_orders(n,r=r)
            print(n,'tuple length',r,'default',default[0],
                  'predicted',predicted[0],predicted[-1], 'best',best[0])
            assert predicted[0]==best[0]
