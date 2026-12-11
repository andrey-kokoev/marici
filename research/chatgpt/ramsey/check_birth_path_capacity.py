"""Exact capacity for the direct-incidence exceptions in BirthPathRepair."""
from check_lift_link_repair import edge, extension_capacity
from check_alternate_lift_capacity import roles


def fixed(i,j):
    (left,x),(right,y) = roles[i],roles[j]
    if left == 'arm' and right == 'old':
        return fixed(j,i)
    if left == 'old' and right == 'arm':
        # The previous hub is position 3; the previous spokes are 2,4.
        if (x == 3 and y != 3) or (x in (2,4) and x == y):
            return not edge(i,j)
    return edge(i,j)


if __name__ == '__main__':
    k = extension_capacity(fixed)
    print(k)
    assert k == 5
