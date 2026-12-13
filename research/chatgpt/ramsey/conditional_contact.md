# Conditional contact determination

Fix a legal parent's full plan answers and the resulting signed class B.
For contacts x,y and an assignment u on other contacts I, form the relation

    R(u) = {(h[x], h[y]) : h in B, h[I] = u}.

Each cell (i,j) is one feasibility query. Conjoin the signed constraints
from [signed recovery](signed_recovery.md) with I=u, x=i, y=j. Eliminate
the unobserved edges by Boolean existential elimination. This constructs
the relation from plan answers without first listing B. It does not imply
an efficiency bound. In particular the relation can have missing cells.

## Operations and tests

* Add a context bit z: split R(u) into R(u,0), R(u,1). Their union is R(u).
  The two parts may overlap. A function in each part need not be a function
  after the split is forgotten.
* A row with two outputs refutes forward determination. A column with two
  inputs refutes reverse determination. These tests include partial domains.
* Only measure transmission when both inputs occur and each has one output.
  Read the two outputs f(0),f(1). They give constant zero, constant one,
  copy or complement. Activity is f(0) XOR f(1). A missing input is not
  evidence of inactivity. An empty context is impossible.
* In these contexts the output is f(0) XOR (activity AND x). Thus control
  of activity differs from control of the offset. For a full square in x,z,
  the change in activity is the mixed Boolean difference in x,z.
* To recover activity from a subset J of I, compare all pairs of measurable
  contexts with different activity. J must meet every difference set of
  these pairs, and that condition suffices. Minimal controllers are the
  minimal transversals. This is functional determination on the contexts,
  not a claim that changing one contact alone is a legal graph operation.

[ConditionalContact.agda](ConditionalContact.agda) constructs the four modes
from witnesses of both inputs, proves active and inactive witnesses cannot
coexist under functionality, and characterizes reversal by absence of a
shared output. The feasibility and controller reductions are deductions.

## Joint control in a live class

Use the [3,4] class in [contact exchange](contact_exchange.md). With Y=1,
choose x=16, y=04, I=(01,02,14,24). The 12 realized contexts are functional;
eight admit both inputs. On those eight only,

    activity = NOT (01 OR 02).

All four assignments to (01,02) occur there. No single coordinate of I
predicts activity. Thus the pair is a minimal controller. This is a rule on
the observed projection; it does not assert a full four-corner square for
fixed values of 14 and 24. [check_conditional_contact.py](check_conditional_contact.py)
checks the complete class, not only representative tables.

## Addition versus refinement

Keep the new row r known. Let B' contain all old h for which h+r and g+r
have identical future answers. Then B is contained in B': every test after
the addition was a test with prefix r before it. `Advance` proves this and
the transfer of feasibility and impossibility. Therefore R(u) is contained
in R'(u) for the same old contacts. Old functional dependencies can be lost
but cannot first appear. A fully measured mode cannot change to a different
functional mode: either it persists or a row becomes ambiguous. A missing
input may become possible. The same inclusions hold for successive prefixes.
If all prior answers are retained, no old alternatives are added. A known
common addition gives no new information about the old contacts in B.

Strict example: take Y edges 01,05,06,12,14,23,25,34,36. Swap sites 1 and 6
to obtain another parent. The original admits rows 45,456 and the second
admits 45,145. Neither admits two additions. After row 45 both children are
legal and terminal. On the original class, I=(01,04)=(1,0), x=23, y=14
has relation {(0,1),(1,1)}. The swapped table adds (1,0) to the possibilities
when only the row and child answers remain. There is no longer a function.
The new ambiguity does not mean a physical change to any old edge.
