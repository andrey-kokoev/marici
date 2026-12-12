{-# OPTIONS --safe --cubical #-}
module PGALocalUniqueOwnerGeometry where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Nat as N using (Nat; suc; zero; _<_)
open import Agda.Builtin.Int using (Int; pos; negsuc)
open import Agda.Builtin.Equality
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import PGAInheritedRelation as I
import PGALocalVoronoiRow as Row
import PGALocalUniqueOwnerLimit as Limit
open import PGALocalPathExecution using (E; N)
open import PGALocalGridFirstPair using (run; ink; s₂)
module R = Row.Row Ref.chart M.p M.q
module W = R.W

natAsym : ∀ i j → (i < j) ≡ true → (j < i) ≡ false
natAsym zero zero ()
natAsym zero (suc _) _ = refl
natAsym (suc _) zero ()
natAsym (suc i) (suc j) = natAsym i j
intAsym : ∀ i j → B.lt i j ≡ true → B.lt j i ≡ false
intAsym (pos i) (pos j) = natAsym i j
intAsym (negsuc i) (negsuc j) = natAsym j i
intAsym (pos _) (negsuc _) ()
intAsym (negsuc _) (pos _) _ = refl
closerAsym : ∀ u x y → B.closer u x y ≡ true → B.closer u y x ≡ false
closerAsym u x y = intAsym (B.d2 u x M.* B.sq (M.Point.w y)) (B.d2 u y M.* B.sq (M.Point.w x))

data In (x : M.Point) : List M.Point → Set where
  head : ∀ {xs} → In x (x ∷ xs)
  tail : ∀ {y xs} → In x xs → In x (y ∷ xs)
get : ∀ f xs x → In x xs → R.all f xs ≡ true → f x ≡ true
get f .(_ ∷ _) x head with f x
... | true = λ _ → refl
... | false = λ ()
get f (y ∷ ys) x (tail h) with f y
... | true = get f ys x h
... | false = λ ()
-- Extract a strict comparison from each asserted unique ownership.
test : M.Point → M.Point → M.Point → Bool
test = R.ownerTest
strict : ∀ xs u x y → In y xs → M.same x y ≡ false → R.only xs u x ≡ true → B.closer u x y ≡ true
strict xs u x y mem diff ok = atY (get (test u x) xs y mem ok) where
  atY : test u x y ≡ true → B.closer u x y ≡ true
  atY rewrite diff = λ h → h

data Empty : Set where
impossible : false ≡ true → Empty
impossible ()
exclusive : ∀ xs u x y → In x xs → In y xs → M.same x y ≡ false → M.same y x ≡ false →
            R.only xs u x ≡ true → R.only xs u y ≡ true → Empty
exclusive xs u x y hx hy xy yx ox oy = bad (strict xs u y x hx yx oy) where
  bad : B.closer u y x ≡ true → Empty
  bad rewrite closerAsym u x y (strict xs u x y hy xy ox) = impossible

-- Match the five abstract opposite-color chords to the actual ordered
-- sites and observations. A missing site or malformed row fails this check.
chords : I.Evidence → Maybe W.State → Bool
chords v (just (W.state _ (a ∷ b ∷ c ∷ d ∷ e ∷ []) obs)) = allFive ok where
  pt : Limit.Site → M.Point
  pt Limit.a = a
  pt Limit.b = b
  pt Limit.c = c
  pt Limit.d = d
  pt Limit.e = e
  ok : Limit.Chord → Bool
  ok t = I.sameE (obs (pt (Limit.left t)) (pt (Limit.right t))) v
  allFive : (Limit.Chord → Bool) → Bool
  allFive f with f Limit.ac | f Limit.ce | f Limit.eb | f Limit.bd | f Limit.da
  ... | true | true | true | true | true = true
  ... | _ | _ | _ | _ | _ = false
chords _ _ = false
fromE : chords I.no (R.push false (run (ink E) s₂)) ≡ true
fromE = refl
fromN : chords I.yes (R.push true (run (ink N) s₂)) ≡ true
fromN = refl
