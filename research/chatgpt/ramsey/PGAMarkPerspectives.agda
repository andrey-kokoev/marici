{-# OPTIONS --safe --cubical #-}
module PGAMarkPerspectives where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; _+_)
import PGAReverseMarkTest as T
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import PGARootProjection as R


-- One operation, evaluated with each end of the same side as root.
-- Pull back the SECOND output along the actual copy correspondence.
rest = T.S.rev M.rest []
module BackSeed = I.Seed M.q M.p rest
module Back = R.Chart M.q M.p rest BackSeed.source
back : I.G.Rel
back x y = T.fold (λ a → T.fold (Back.relation a) (T.S.images y)) (T.S.images x)

-- Geometry and observations stay separate. These counts concern only
-- unordered pairs of distinct live sites. Track conflicts independently.
data Class : Set where agree opposite firstOnly secondOnly absent conflict : Class
classify : I.Evidence → I.Evidence → Class
classify (I.ev true true) _ = conflict
classify _ (I.ev true true) = conflict
classify (I.ev false false) (I.ev false false) = absent
classify (I.ev false false) _ = secondOnly
classify _ (I.ev false false) = firstOnly
classify x y with I.sameE x y
... | true = agree
... | false = opposite

hit : Class → Class → Nat
hit agree agree = 1
hit opposite opposite = 1
hit firstOnly firstOnly = 1
hit secondOnly secondOnly = 1
hit absent absent = 1
hit conflict conflict = 1
hit _ _ = 0
count : Class → Nat
count c = I.Audit.tally (λ x y → hit c (classify (R.Peak.relation x y) (back x y))) M.expected

record Counts : Set where
  constructor counts
  field bothSame bothOpposed forwardOnly reverseOnly neither inconsistent : Nat
result = counts (count agree) (count opposite) (count firstOnly) (count secondOnly) (count absent) (count conflict)

audit : result ≡ counts 54 3 4 2 73 0
audit = refl
