{-# OPTIONS --safe --cubical #-}
module PGASiteTransfer where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import PGAAbstractJourney
import PGAMarkedReflection as M
import PGAFrameReturnLaw as R

-- Strict maps of the operations used to generate sites. No relation,
-- membership test, boundary reader, or generated site list is a premise.
module Transfer (π ρ : Plane) (f : Plane.Point π → Plane.Point ρ)
                (g : Plane.Line π → Plane.Line ρ) where
  module P = Plane π
  module Q = Plane ρ
  module A = Walk π
  module B = Walk ρ
  record Laws : Set where
    field
      eq : ∀ x y → Q.same (f x) (f y) ≡ P.same x y
      join : ∀ x y → Q.join (f x) (f y) ≡ g (P.join x y)
      mirror : ∀ l x → Q.mirror (g l) (f x) ≡ f (P.mirror l x)
      midpoint : ∀ x y → Q.midpoint (f x) (f y) ≡ f (P.midpoint x y)

  module Proof (laws : Laws) where
    open Laws laws
    has : ∀ zs x → B.G.has (M.map f zs) (f x) ≡ A.G.has zs x
    has [] x = refl
    has (z ∷ zs) x rewrite eq z x | has zs x = refl
    unique : ∀ zs → B.unique (M.map f zs) ≡ M.map f (A.unique zs)
    unique [] = refl
    unique (z ∷ zs) rewrite has zs z with A.G.has zs z
    ... | true = unique zs
    ... | false rewrite unique zs = refl
    append : ∀ xs ys → M.map f xs M.++ M.map f ys ≡ M.map f (xs M.++ ys)
    append [] ys = refl
    append (x ∷ xs) ys rewrite append xs ys = refl
    reflected : ∀ l xs → M.map (Q.mirror (g l)) (M.map f xs) ≡ M.map f (M.map (P.mirror l) xs)
    reflected l [] = refl
    reflected l (x ∷ xs) rewrite mirror l x | reflected l xs = refl
    images : ∀ xs ls → B.images (M.map f xs) (M.map g ls) ≡ M.map f (A.images xs ls)
    images xs [] = refl
    images xs (l ∷ ls) rewrite reflected l xs | images xs ls = append (M.map (P.mirror l) xs) (A.images xs ls)
    lines : ∀ x zs → B.G.lines (f x) (M.map f zs) ≡ M.map g (A.G.lines x zs)
    lines x [] = refl
    lines x (z ∷ zs) rewrite join x z | lines z zs = refl
    close : ∀ zs x → B.G.close (M.map f zs) (f x) ≡ M.map f (A.G.close zs x)
    close [] x = refl
    close (z ∷ zs) x rewrite close zs x = refl

    grow : ∀ p q zs → B.unique (B.images (M.map f (p ∷ q ∷ zs)) (B.G.lines (f q) (B.G.close (M.map f zs) (f p)))) ≡ M.map f (A.unique (A.images (p ∷ q ∷ zs) (A.G.lines q (A.G.close zs p))))
    grow p q zs rewrite close zs p | lines q (A.G.close zs p) | images (p ∷ q ∷ zs) (A.G.lines q (A.G.close zs p)) = unique (A.images (p ∷ q ∷ zs) (A.G.lines q (A.G.close zs p)))

    module Frame (p q : P.Point) (h k : Bool) where
      module S = R.Theorem π p q h
      module T = R.Theorem ρ (f p) (f q) k
      -- Different hands are allowed, e.g. for an orientation reversal.
      module Turns (n : T.near ≡ f S.near) (d : T.far ≡ f S.far) where
        rest : T.rest ≡ M.map f S.rest
        rest rewrite n | d | midpoint q S.far | midpoint S.far S.near = refl
        peak-sites : T.xs ≡ M.map f S.xs
        peak-sites = move T.rest rest where
          move : ∀ zs → zs ≡ M.map f S.rest → B.unique (B.images (f p ∷ f q ∷ zs) (B.G.lines (f q) (B.G.close zs (f p)))) ≡ M.map f S.xs
          move .(M.map f S.rest) refl = grow p q S.rest
