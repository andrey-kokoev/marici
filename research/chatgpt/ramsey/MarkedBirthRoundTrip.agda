{-# OPTIONS --cubical --safe #-}
module MarkedBirthRoundTrip where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
import FirstMarkedBirth as F
import OpenedBoundaryBank as O
import SharedBoundaryFill as U
import TipBankContinuation as T
import PairForwardSeed as P
import SewnCornerSpoke as S
open import PairSeedReplay using (Lift; old; arm; hub)

-- Only equality, the signed graph, the site list and the directed mark
-- enter the reader. No constructor of an input site is inspected.
module Lower {X : Set} (eq edge : X → X → Bool) (xs : List X) (pole head : X) where
  bank = T.filter (edge pole) xs
  headBank = T.filter (edge head) xs
  module Outside = U.Fill eq edge (O.every headBank) (λ x → x)
  module Inside = U.Fill eq edge (O.every bank) (λ x → x)
  walk : List X → X → X → O.WalkResult X
  walk [] prev x = O.exhausted
  walk (_ ∷ fuel) prev x with Inside.fork head x
  ... | true = O.done (x ∷ [])
  ... | false with T.filter (λ z → P.and (S.not (eq z prev)) (P.and (edge x z) (S.not (Inside.fork x z)))) bank
  ...   | z ∷ [] = O.prepend x (walk fuel x z)
  ...   | _ = O.branch
  pent : O.WalkResult X
  pent with T.filter (Outside.fork pole) headBank
  ... | prev ∷ [] = walk bank prev head
  ... | _ = O.branch

module Cut (k : Bool) where
  module G = F.Run k
  e = F.liftEq G.B.same
  head : G.V
  head = arm (O.corner O.here)
  module D = Lower e G.edge G.sites hub head

module A = Cut true
-- The historical embedding is used only as a test oracle.
expected : List A.G.V
expected = arm (O.corner O.here) ∷ arm (O.spoke O.here) ∷ arm (O.spoke (O.more (O.more O.here))) ∷ arm (O.corner (O.more (O.more O.here))) ∷ arm (O.corner (O.more O.here)) ∷ []
-- Compare the signed induced graph, not only the vertex sequence.
cycleOK : ∀ {X Y : Set} → (X → X → Bool) → (Y → Y → Bool) → List X → List Y → Bool
cycleOK {X} {Y} f g xs ys = rows xs ys where
  row : X → Y → List X → List Y → Bool
  row x y [] [] = true
  row x y (a ∷ as) (b ∷ bs) = P.and (P.iff (f x a) (g y b)) (row x y as bs)
  row _ _ _ _ = false
  rows : List X → List Y → Bool
  rows [] [] = true
  rows (x ∷ as) (y ∷ bs) = P.and (row x y xs ys) (rows as bs)
  rows _ _ = false
oldCycle = P.at P.p0 ∷ P.at P.p1 ∷ P.at P.p2 ∷ P.at P.p3 ∷ P.at P.p4 ∷ []
signs : cycleOK A.G.edge P.edge expected oldCycle ≡ true
signs = refl
firstCut : A.D.pent ≡ O.done expected
firstCut = refl
module C = Cut false
otherCut : C.D.pent ≡ O.done expected
otherCut = refl
