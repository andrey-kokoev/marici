{-# OPTIONS --cubical --safe #-}
module PairGrowthApplicability where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import IsolatedGraphMove
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import RawPentagonInverse as U
import PairPentagonLink as L
import SecondBirthLink as B
import TipBankContinuation as T
import OpenedBoundaryBank as O
import PairForwardSeed as P
import IncidenceChoiceInvariant as C
import SewnCornerSpoke as S
open R using (ap; join)
open C using (sym)

every : ∀ {X : Set} (xs : List X) (p : X → Bool) → (∀ i → p (name {xs = xs} i) ≡ true) → O.every xs p ≡ true
every [] p all = refl
every (x ∷ xs) p all rewrite all here = every xs p (λ i → all (there i))

module Pair {X : Set} (e r : X → X → Bool) (xs : List X) (a b : X) where
  module D = L.Live e r xs a b
  open D using (g; module V; module W)
  module Src = U.Source e r xs a b
  module Pick = U.Select (e b)
  tipLoop : V.simple ≡ true → V.represented b ≡ true → ∀ i → e b (name i) ≡ true → r b (name i) ≡ false
  tipLoop simple rep i hit with T.filter (e b) xs in h
  ... | [] = absurd (C.no rep)
  ... | _ ∷ _ ∷ _ = absurd (C.no rep)
  ... | y ∷ [] = join row (join (ap (λ z → r z (name i)) (sym atTip)) (Src.simpleAt simple i)) where
    module Q = Pick.One (Pick.pick xs y h)
    atTip = join (ap name (Q.unique i hit)) Q.value
    p = λ z → P.and (P.iff (e b z) (e z b)) (P.and (P.iff (r b z) (r y z)) (P.iff (r z b) (r z y)))
    row = L.iffEq _ _ (L.lAnd (P.iff (r b (name i)) (r y (name i))) (L.rAnd (P.iff (e b (name i)) (e (name i) b)) (L.at p i rep)))
  module Good (valid : J.View.valid g ≡ true) (iso : Iso R.birthPair g) where
    cover = L.carry (reverseIso iso) L.pairCovered
    live = L.rAnd V.simple valid
    ra = L.lAnd (V.represented a) live
    rb = L.lAnd (V.represented b) (L.rAnd (V.represented a) live)
    noNext : ∀ i → D.pred (name i) ≡ false
    noNext i with e (name i) a in h
    ... | true = refl
    ... | false = tipLoop (L.lAnd V.simple valid) rb i (tip (e a (name i)) (join (D.repSym a i ra) h) (cover i)) where
      tip : ∀ t {u} → t ≡ false → P.or t u ≡ true → u ≡ true
      tip false refl p = p
    none : ∀ ys → (∀ i → D.pred (name {xs = ys} i) ≡ false) → W.choose D.pred ys ≡ W.none
    none [] _ = refl
    none (y ∷ ys) f rewrite f here = none ys (λ i → f (there i))
    opened : W.opened ≡ O.done []
    opened = fuel xs (Iso.f iso here) refl where
      fuel : ∀ ys → Slot ys → ys ≡ xs → W.tailPath ys a b ≡ O.done []
      fuel (y ∷ ys) _ _ rewrite none xs noNext = refl
    all : O.every xs (λ z → P.or (e a z) (D.L.has z (b ∷ []))) ≡ true
    all = every xs _ ok where
      ok : ∀ i → P.or (e a (name i)) (D.L.has (name i) (b ∷ [])) ≡ true
      ok i with e a (name i) | e (name i) b in h | cover i
      ... | true | _ | _ = refl
      ... | false | true | _ = refl
      ... | false | false | t = absurd (C.no (join (sym h) (join (sym (D.repSym b i rb)) t)))
    grows : R.up g ≡ J.to (R.Output.result ([] {A = X}))
    grows rewrite valid | opened | all | opened = refl

-- No order, carrier, success or recovery premise. The input evidence
-- describes only the graph on which up must operate.
record Trip (g : J.Graph) : Set₁ where
  field output : J.Graph
        grown : R.up g ≡ J.to output
        pentagon : Iso output R.birthPent
        undone : U.Restores g (R.down output)
trip : ∀ g → J.View.valid g ≡ true → Iso R.birthPair g → Trip g
trip (J.graph _ _ _ _ J.bare) _ iso = absurd (C.no (sym (Iso.markKind iso)))
trip g@(J.graph X e r xs (J.arc a b)) valid iso = record
  { output = R.Output.result ([] {A = X}) ; grown = grown ; pentagon = pent ; undone = U.forwardUndo g _ grown pent } where
  grown = Pair.Good.grows e r xs a b valid iso
  pent = reverseIso (L.basePent {X})
