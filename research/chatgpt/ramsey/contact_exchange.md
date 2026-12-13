# When can we reverse a determination?

Use all states with identical answers to all plans. For a contact set I,
restrict attention to pairs of states that agree on I. Let S_I(e) consist
of those pairs that differ at e. Thus e is in cl(I) iff S_I(e) is empty.

[ContactExchange.agda](ContactExchange.agda) proves that functional
determination gives a closure operator. It proves that x determines y given
I iff S_I(y) is contained in S_I(x). Thus exchange holds iff, for every I,
the distinct nonempty supports form an antichain under inclusion. This is
a condition on pairs of states, not on the supports of individual flips.

## Local mechanism

Partition the states by their values on I. Within a part, if y is a function
of x and varies, the function on bits is identity or complement. If y is
constant but x varies, the reverse fails there. Thus a strict failure of
exchange combines two parts: one transmits the bit, another loses it. This
also proves exchange for affine classes. Translation between any two nonempty
parts of an affine class preserves the sets of varying coordinates. More
generally it suffices that for every I each contact varies in all parts or
in none. These are deductions, not additional Agda proofs.

## A live class with a one-way determination

Rule [3,4], labels 0 through 6. Specify Y by 03,05,06,12,14,16,23,25,34;
all remaining contacts are N. The passing rows have Y sets 45 and 456.
Two new sites cannot have mutual Y because both meet 4 in Y. They cannot
have mutual N because they both meet 0123 in N and those four sites contain
an N edge. Every plan restricts to its individual rows. Thus legality and
exactly these rows characterize the full signed class.

[check_exchange.py](check_exchange.py) checks the class by using both
passing rows to restrict candidates. On 01236 there is no N triangle by row
45, and no Y triangle by legality. Thus the Y graph there is a five-cycle
(see [relational recovery](relational_recovery.md)). Row 456 forces 456 to
be an N triangle. The script varies every other edge and checks legality
and every row. It finds 24 tables. In order a=01, b=04, x=23, y=14, their
projection is exactly the graph of y = b XOR (a OR x) on all eight inputs.
For a=b=0, y=x. For a=1,b=0, y=1 for both values of x. This violates
exchange with I={01,04}. The nonlinear term ax in y=b+a+x+ax explains why
the variation in x is transmitted in some parts and lost in others.

## What survives of duality?

For any target y take the family of difference sets of pairs disagreeing
at y, remove y from each, and retain only inclusion-minimal sets. Minimal
determining sets excluding y are exactly the minimal transversals of this
family. Applying the transversal operation twice recovers the family:
a set meeting every transversal must contain some original member, since
otherwise its complement is a transversal. This includes the empty family
and the family containing the empty set. This duality does not require
exchange. Its two sides are differences and determining sets, not two
interchangeable contacts.
