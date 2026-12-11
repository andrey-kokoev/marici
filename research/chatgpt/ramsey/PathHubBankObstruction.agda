{-# OPTIONS --cubical --safe #-}
module PathHubBankObstruction where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import PentagonForwardMark using (Direction; north; east; south; west)
import ConeHistoryEight as H
import PairForwardSeed as P
import BirthPathRepair as B
import PairSeedReplay as L
import ComplementArmLift as C
open P using (and; or)

-- A five-role positive incidence pattern: no assumptions on other links.
patternAt : ∀ {X : Set} → (X → X → Bool) → (X → X → Bool) → X → X → X → X → X → Bool
patternAt eq e p q x y z = and distinct (and (both x) (and (both y) (both z))) where
  distinct = C.flip (or (eq p q) (or (eq x y) (or (eq x z) (eq y z))))
  both : _ → Bool
  both v = and (e p v) (e q v)

same : H.Vertex → H.Vertex → Bool
same (H.c i) (H.c j) = H.eq i j
same (H.s i) (H.s j) = H.eq i j
same _ _ = false
D : (Direction → Bool) → Bool
D f = and (f north) (and (f south) (and (f east) (f west)))
all : (H.Vertex → Bool) → Bool
all f = and (D (λ i → f (H.c i))) (D (λ i → f (H.s i)))
frameExcludes : all (λ p → all (λ q → all (λ x → all (λ y → all (λ z → C.flip (patternAt same H.red p q x y z)))))) ≡ true
frameExcludes = refl

-- i is either seed end. The exchange gives the same obstruction.
old : P.Vertex → B.Site
old x = B.keep (L.old x)
guest = B.add
blue : B.Site → B.Site → Bool
blue x y = C.flip (B.edge x y)
local : P.End → Bool
local i = and (and (inBank p) (and (inBank q) (and (inBank x) (and (inBank y) (inBank z)))))
              (patternAt B.eq blue p q x y z) where
  inBank = blue (B.keep L.hub)
  p = old (P.arm i)
  q = guest (P.old i)
  x = old (P.old (P.other i))
  y = old (P.arm (P.other i))
  z = guest (P.old (P.other i))
hubContains : ∀ i → local i ≡ true
hubContains P.left = refl
hubContains P.right = refl
