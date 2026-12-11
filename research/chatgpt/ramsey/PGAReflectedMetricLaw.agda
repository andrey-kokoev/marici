{-# OPTIONS --safe --cubical #-}
module PGAReflectedMetricLaw where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
import ReflectedPGACarrier as C
import PGAInheritedRelation as I
open I using (Evidence; ev; merge)
open I.Evidence using (blue)

-- Only need preservation of this one length, in the forward implication.
module Law {X L : Set} (eq : X → X → Bool) (join : X → X → L)
  (mir : L → X → X) (metric : X → X → X → X → Bool)
  (p q : X) (rest : List X) (src : X → X → Evidence) (hs : List L) where
  module G = I.Grow eq join mir metric
  module T = G.FromHinges p q rest src hs
  Hit : X → X → Set
  Hit = λ x y → metric p q x y ≡ true
  Keeps : (X → X) → Set
  Keeps f = ∀ x y → Hit x y → Hit (f x) (f y)
  data Member (l : L) : List L → Set where
    head : ∀ {ls} → Member l (l ∷ ls)
    tail : ∀ {h ls} → Member l ls → Member l (h ∷ ls)
  Allowed : List L → Set
  Allowed ls = ∀ {l} → Member l ls → Keeps (mir l)
  module Proof
    (seed : ∀ x y → C.and (G.has T.poly x) (G.has T.poly y) ≡ true → Hit x y → blue (src x y) ≡ false)
    (isometry : Allowed hs) (mark : src p q ≡ I.yes) where
    clean : ∀ a b → blue a ≡ false → blue b ≡ false → blue (merge a b) ≡ false
    clean (ev _ _) (ev _ _) refl refl = refl
    base : ∀ x y → Hit x y → blue (T.identity x y) ≡ false
    base x y hit with C.and (G.has T.poly x) (G.has T.poly y) in e
    ... | false = refl
    ... | true = seed x y e hit
    prefix : ∀ ls a b undo u v → Allowed ls → Keeps undo → Hit u v → blue (T.prefixes ls a b undo u v) ≡ false
    prefix [] a b undo u v alg k h = refl
    prefix (l ∷ ls) a b undo u v alg k h with C.and (T.live (mir l a)) (T.live (mir l b))
    ... | false = refl
    ... | true = clean (T.identity (undo (mir l u)) (undo (mir l v))) (T.prefixes ls (mir l a) (mir l b) (λ x → undo (mir l x)) u v) (base _ _ (step u v h)) (prefix ls _ _ _ u v (λ m → alg (tail m)) step h) where
      step : Keeps (λ x → undo (mir l x))
      step x y z = k _ _ (alg head x y z)
    starts : ∀ ls u v → Allowed ls → Hit u v → blue (T.starts ls u v) ≡ false
    starts [] u v alg h = refl
    starts (l ∷ ls) u v alg h = clean (T.prefixes (l ∷ ls) p q (λ x → x) u v) (T.starts ls u v) (prefix (l ∷ ls) p q (λ x → x) u v alg (λ _ _ z → z) h) (starts ls u v (λ m → alg (tail m)) h)
    paint : ∀ a b → blue a ≡ false → blue b ≡ false → merge a (merge b I.yes) ≡ I.yes
    paint (ev false _) (ev false _) refl refl = refl
    paint (ev false _) (ev true _) refl refl = refl
    paint (ev true _) (ev _ _) refl refl = refl
    exact : ∀ u v → eq u v ≡ false → C.and (T.live u) (T.live v) ≡ true → Hit u v → T.relation u v ≡ I.yes
    exact u v diff live h rewrite diff | live | h | mark = paint (T.identity u v) (T.starts hs u v) (base u v h) (starts hs u v isometry h)
