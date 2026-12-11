{-# OPTIONS --safe --cubical #-}
module PGAFillTransfer where

open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (suc)
open import PGAAbstractJourney
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import PGAPartnerClosure as K
import PGAClosedJourney as D
import PGALocalOrderLaw as Law

data In {X : Set} (x : X) : List X → Set where
  here : ∀ {xs} → In x (x ∷ xs)
  later : ∀ {z xs} → In x xs → In x (z ∷ xs)

-- Pull back only observations on the listed sites. Off-list values need
-- not agree, and no inverse map on either plane is required.
module Transfer (π ρ : Plane) (f : Plane.Point π → Plane.Point ρ) where
  module A = Walk π
  module B = Walk ρ
  X = Plane.Point π
  image = M.map f
  size : ∀ xs → B.length (image xs) ≡ A.length xs
  size [] = refl
  size (x ∷ xs) rewrite size xs = refl
  cong : ∀ {U V : Set} (g : U → V) {a b} → a ≡ b → g a ≡ g b
  cong g refl = refl
  fuel : ∀ n → B.limit n ≡ A.limit n
  fuel Agda.Builtin.Nat.zero = refl
  fuel (suc n) = cong (Agda.Builtin.Nat._+_ n) (fuel n)
  EqAt : X → List X → Set
  EqAt x xs = ∀ {z} → In z xs → Plane.same ρ (f x) (f z) ≡ Plane.same π x z
  index : ∀ x xs → EqAt x xs → B.index (f x) (image xs) ≡ A.index x xs
  index x [] e = refl
  index x (z ∷ zs) e rewrite e here with Plane.same π x z
  ... | true = refl
  ... | false rewrite index x zs (λ i → e (later i)) = refl

  module Raw (r : A.Rel) (s : B.Rel) where
    row : ∀ x ys → (∀ {y} → In y ys → s (f x) (f y) ≡ r x y) → M.map (s (f x)) (image ys) ≡ M.map (r x) ys
    row x [] e = refl
    row x (y ∷ ys) e rewrite e here | row x ys (λ i → e (later i)) = refl
    rows : ∀ xs ys → (∀ {x y} → In x xs → In y ys → s (f x) (f y) ≡ r x y) → M.map (λ z → M.map (s z) (image ys)) (image xs) ≡ M.map (λ x → M.map (r x) ys) xs
    rows [] ys e = refl
    rows (x ∷ xs) ys e rewrite row x ys (e here) | rows xs ys (λ i → e (later i)) = refl

    module Sites (xs : List X) (p : X) (ep : EqAt p xs)
      (eq : ∀ {x} → In x xs → EqAt x xs)
      (raw : ∀ {x y} → In x xs → In y xs → s (f x) (f y) ≡ r x y) where
      readback : ∀ t {x y} (i : In x xs) (j : In y xs) → B.deliver (image xs) s t (f x) (f y) ≡ A.deliver xs r t x y
      readback t {x} {y} i j rewrite raw i j with r x y
      ... | I.ev false false rewrite eq i j with Plane.same π x y
      ...   | true = refl
      ...   | false rewrite index x xs (eq i) | index y xs (eq j) = refl
      readback t i j | I.ev false true = refl
      readback t i j | I.ev true b = refl
      -- Both implementations call this same index-only closure algorithm.
      close : ∀ k n steps root → K.Table → K.Table
      close k n steps root t = D.Iterate.go (Law.Pass.pass k vs) (D.zipEq (D.zipEq I.sameE)) steps (K.Pass.table vs t (Law.Pass.partner k vs t root)) where vs = K.range n
      table : ∀ k → close k (B.length (image xs)) (B.limit (B.length (image xs))) (B.index (f p) (image xs)) (M.map (λ z → M.map (s z) (image xs)) (image xs)) ≡ close k (A.length xs) (A.limit (A.length xs)) (A.index p xs) (M.map (λ x → M.map (r x) xs) xs)
      table k rewrite size xs | index p xs ep | rows xs xs raw = cong (λ steps → close k (A.length xs) steps (A.index p xs) (M.map (λ x → M.map (r x) xs) xs)) (fuel (A.length xs))
      fill : ∀ k {x y} (i : In x xs) (j : In y xs) → B.fill k (f p) (image xs) s (f x) (f y) ≡ A.fill k p xs r x y
      fill k i j rewrite table k = readback _ i j

  -- Equality of the materialized tables lets the same audit check both.
  materialize : ∀ k p xs r s (ep : EqAt p xs)
    (eq : ∀ {x} → In x xs → EqAt x xs)
    (raw : ∀ {x y} → In x xs → In y xs → s (f x) (f y) ≡ r x y) →
    M.map (λ x → M.map (B.fill k (f p) (image xs) s x) (image xs)) (image xs) ≡
    M.map (λ x → M.map (A.fill k p xs r x) xs) xs
  materialize k p xs r s ep eq raw = Raw.rows (A.fill k p xs r) (B.fill k (f p) (image xs) s) xs xs (Raw.Sites.fill r s xs p ep eq raw k)
