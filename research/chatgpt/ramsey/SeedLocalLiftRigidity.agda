{-# OPTIONS --cubical --safe #-}
module SeedLocalLiftRigidity where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P
import ComplementArmLift as L
open import PairSeedReplay using (old; arm; hub)
open P using (and; or; iff)
open L using (Site)

-- Seed-normalized tables. A local rule can distinguish equal labels,
-- neighbors, and distinct nonneighbors. The pair realizes the first two
-- cases and fixes both hub colors. Only the last column is unobserved.
mask : Bool → Bool → Site → Site → Bool
mask c a (old x) (arm y) = or (L.pentEq x y) (or (P.edge x y) c)
mask c a (arm y) (old x) = or (L.pentEq x y) (or (P.edge x y) c)
mask c a (arm x) (arm y) = or (L.pentEq x y) (or (P.edge x y) a)
mask _ _ _ _ = true

link : Bool → Bool → Site → Site → Bool
link c a x y = and (mask c a x y) (L.result x y)

original : ∀ x y → link true true x y ≡ L.result x y
original x y with mask true true x y in m
... | true = refl
... | false = impossible x y m where
  on : ∀ b d → or b (or d true) ≡ true
  on true d = refl
  on false true = refl
  on false false = refl
  always : ∀ x y → mask true true x y ≡ true
  always (old x) (arm y) = on (L.pentEq x y) (P.edge x y)
  always (arm y) (old x) = on (L.pentEq x y) (P.edge x y)
  always (arm x) (arm y) = on (L.pentEq x y) (P.edge x y)
  always (old _) (old _) = refl
  always (old _) hub = refl
  always (arm _) hub = refl
  always hub _ = refl
  bad : ∀ {b : Bool} {A : Set} → b ≡ true → b ≡ false → A
  bad refl ()
  impossible : ∀ x y → mask true true x y ≡ false → false ≡ L.result x y
  impossible x y = bad (always x y)

safe : Bool → Bool → Site → Site → Site → Site → Bool
safe c a x y z w = or repeated (L.flip mono) where
  repeated = or (L.eq x y) (or (L.eq x z) (or (L.eq x w) (or (L.eq y z) (or (L.eq y w) (L.eq z w)))))
  e = link c a
  same = iff (e x y)
  mono = and (same (e x z)) (and (same (e x w)) (and (same (e y z)) (and (same (e y w)) (same (e z w)))))

Legal : Bool → Bool → Set
Legal c a = ∀ x y z w → safe c a x y z w ≡ true
O A : P.Pos → Site
O i = old (P.at i)
A i = arm (P.at i)
open P using (p0; p1; p2; p3; p4)

-- With a blue nonneighbor arm link all distinct arms are mutually blue.
-- Otherwise a blue cross column blocks on an old diagonal and an arm pair.
forced : ∀ c a → Legal c a → and c a ≡ true
forced true true _ = refl
forced true false ok = ok (A p0) (A p1) (A p2) (A p3)
forced false false ok = ok (A p0) (A p1) (A p2) (A p3)
forced false true ok = ok (O p0) (O p2) (A p3) (A p4)
