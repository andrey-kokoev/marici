{-# OPTIONS --safe --cubical #-}
module PGAProjectiveSiteTransfer where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import PGAAbstractJourney
import PGAMarkedReflection as M
import PGAFrameReturnLaw as R

-- Lists correspond in order; their entries need not be equal as Agda terms.
data Rows {X Y : Set} (rel : X → Y → Set) : List X → List Y → Set where
  nil : Rows rel [] []
  cons : ∀ {x y xs ys} → rel x y → Rows rel xs ys → Rows rel (x ∷ xs) (y ∷ ys)

module Transfer (π ρ : Plane) where
  module P = Plane π
  module Q = Plane ρ
  module A = Walk π
  module B = Walk ρ
  module Law (Pt : P.Point → Q.Point → Set) (Ln : P.Line → Q.Line → Set) where
    record Ops : Set where
      field
        compare : ∀ {x X y Y} → Pt x X → Pt y Y → P.same x y ≡ Q.same X Y
        join : ∀ {x X y Y} → Pt x X → Pt y Y → Ln (P.join x y) (Q.join X Y)
        mirror : ∀ {l L x X} → Ln l L → Pt x X → Pt (P.mirror l x) (Q.mirror L X)
        midpoint : ∀ {x X y Y} → Pt x X → Pt y Y → Pt (P.midpoint x y) (Q.midpoint X Y)
    module Proof (o : Ops) where
      open Ops o
      has : ∀ {xs ys x y} → Rows Pt xs ys → Pt x y → A.G.has xs x ≡ B.G.has ys y
      has nil a = refl
      has (cons b t) a rewrite compare b a | has t a = refl
      unique : ∀ {xs ys} → Rows Pt xs ys → Rows Pt (A.unique xs) (B.unique ys)
      unique nil = nil
      unique (cons {x} {y} {xs} {ys} a t) rewrite has t a with B.G.has ys y
      ... | true = unique t
      ... | false = cons a (unique t)
      close : ∀ {xs ys x y} → Rows Pt xs ys → Pt x y → Rows Pt (A.G.close xs x) (B.G.close ys y)
      close nil a = cons a nil
      close (cons b t) a = cons b (close t a)
      lines : ∀ {xs ys x y} → Pt x y → Rows Pt xs ys → Rows Ln (A.G.lines x xs) (B.G.lines y ys)
      lines a nil = nil
      lines a (cons b t) = cons (join a b) (lines b t)
      append : ∀ {xs ys us vs} → Rows Pt xs ys → Rows Pt us vs → Rows Pt (xs M.++ us) (ys M.++ vs)
      append nil t = t
      append (cons a s) t = cons a (append s t)
      copy : ∀ {l L xs ys} → Ln l L → Rows Pt xs ys → Rows Pt (M.map (P.mirror l) xs) (M.map (Q.mirror L) ys)
      copy l nil = nil
      copy l (cons a t) = cons (mirror l a) (copy l t)
      images : ∀ {xs ys ls ms} → Rows Pt xs ys → Rows Ln ls ms → Rows Pt (A.images xs ls) (B.images ys ms)
      images t nil = t
      images t (cons l ls) = append (copy l t) (images t ls)
      module Frame (p q : P.Point) (u v : Q.Point) (h k : Bool) where
        module S = R.Theorem π p q h
        module T = R.Theorem ρ u v k
        peak : Pt p u → Pt q v → Pt S.near T.near → Pt S.far T.far → Rows Pt S.xs T.xs
        peak a b n d = unique (images (cons a (cons b rest)) (lines b (close rest a))) where
          rest : Rows Pt S.rest T.rest
          rest = cons (midpoint b d) (cons (midpoint d n) (cons n nil))
