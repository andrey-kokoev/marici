{-# OPTIONS --cubical --safe #-}
module ConeFrameNaturality where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P
open import PentagonForwardMark

-- Equality below is equality of projective objects, not equality of raw
-- homogeneous representatives. Only the displayed construction terms are
-- used; values of totalized join/meet on degenerate arguments do not matter.
record Geometry : Set₁ where
  field Point Line : Set
        join : Point → Point → Line
        meet : Line → Line → Point
        on : Point → Line → Bool
open Geometry
record Map (G K : Geometry) : Set where
  field pt : Point G → Point K
        ln : Line G → Line K
        joins : ∀ a b → ln (join G a b) ≡ join K (pt a) (pt b)
        meets : ∀ a b → pt (meet G a b) ≡ meet K (ln a) (ln b)
        incidence : ∀ a b → on K (pt a) (ln b) ≡ on G a b
open Map

data Name : Set where A B H Q : Name
mutual
  data X : Set where
    named : Name → X
    crossL : L → L → X
  data L : Set where
    crossP : X → X → L

module Eval (G : Geometry) (f : Name → Point G) where
  mutual
    x : X → Point G
    x (named a) = f a
    x (crossL a b) = meet G (l a) (l b)
    l : L → Line G
    l (crossP a b) = join G (x a) (x b)

ab = crossP (named A) (named B)
ah = crossP (named A) (named H)
bh = crossP (named B) (named H)
vtx : P.Pos → X
vtx P.p0 = named A
vtx P.p1 = named B
vtx P.p2 = crossL (crossP (named A) (named Q)) bh
vtx P.p3 = named H
vtx P.p4 = crossL ah (crossP (named B) (named Q))

mapWalk : ∀ {S T : Set} → (S → T) → Walk S → Walk T
mapWalk h (walk a b c d e) = walk (h a) (h b) (h c) (h d) (h e)
mapSlot : ∀ {S T : Set} → (S → T) → Slot S → Slot T
mapSlot h (retained x) = retained (h x)
mapSlot h extraSpoke = extraSpoke
mapSlot h extraCorner = extraCorner
mapSlot h lastSpoke = lastSpoke
mapSlot h (afterSpoke d) = afterSpoke d

module Build (G : Geometry) (f : Name → Point G) where
  open Eval G f
  p : P.Pos → Point G
  p i = x (vtx i)
  w = walk (p P.p0) (p P.p1) (p P.p2) (p P.p3) (p P.p4)
  hit : P.Pos → L → Bool
  hit i b = on G (p i) (l b)
  sign : P.Pos → P.Pos → Bool
  sign i j with P.eq i j
  ... | true = false
  ... | false = P.or (both ab) (P.or (P.and (both ah) (has P.p4)) (P.and (both bh) (has P.p2))) where
    both : L → Bool
    both b = P.and (hit i b) (hit j b)
    has : P.Pos → Bool
    has k = P.or (P.eq i k) (P.eq j k)

sym : ∀ {T : Set} {a b : T} → a ≡ b → b ≡ a
sym refl = refl
module Compare {G K : Geometry} (h : Map G K) (f : Name → Point G) (g : Name → Point K)
               (names : ∀ a → pt h (f a) ≡ g a) where
  module E = Eval G f
  module F = Eval K g
  module C = Build G f
  module D = Build K g
  mutual
    points : ∀ a → pt h (E.x a) ≡ F.x a
    points (named a) = names a
    points (crossL a b) rewrite meets h (E.l a) (E.l b) | lines a | lines b = refl
    lines : ∀ b → ln h (E.l b) ≡ F.l b
    lines (crossP a b) rewrite joins h (E.x a) (E.x b) | points a | points b = refl
  hits : ∀ i b → D.hit i b ≡ C.hit i b
  hits i b rewrite sym (points (vtx i)) | sym (lines b) = incidence h _ _
  signs : ∀ i j → D.sign i j ≡ C.sign i j
  signs i j with P.eq i j
  ... | true = refl
  ... | false rewrite hits i ab | hits j ab | hits i ah | hits j ah | hits i bh | hits j bh = refl
  ordered : mapWalk (pt h) C.w ≡ D.w
  ordered rewrite points (vtx P.p0) | points (vtx P.p1) | points (vtx P.p2) | points (vtx P.p3) | points (vtx P.p4) = refl
  mark : mapWalk (mapSlot (pt h)) (forward C.w) ≡ forward D.w
  mark rewrite points (vtx P.p1) | points (vtx P.p2) = refl
