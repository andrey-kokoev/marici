{-# OPTIONS --safe --cubical #-}
module PGARootProjection where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Int using (pos)
import ReflectedPGACarrier as C
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import PGAInheritedRelation as I
import PGAHingeObstruction as H
open I using (ev; Evidence; missing; merge)

-- Root only: do NOT relocate this rule to an arbitrary seed vertex.
-- Sweep the boundary hinges once. Every incident copy contributes; the
-- evidence union exposes disagreement instead of choosing a history.
module RootHinges {X L : Set} (eq : X → X → Bool) (join : X → X → L)
  (mir : L → X → X) (metric par : X → X → X → X → Bool)
  (insideStrip : X → X → X → Bool) (p q : X) (rest : List X)
  (src : X → X → Evidence) (hs : List L) where
  module K = H.LocalHinges eq join mir metric p q rest src hs
  colored : Bool → Evidence
  colored true = src p q
  colored false with src p q
  ... | ev r b = ev b r
  copy : L → X → Evidence
  copy l x with K.G.has K.T.poly (mir l x)
  ... | false = missing
  ... | true with eq p (mir l p) | par p q p (mir l p)
  ...   | true | _ = src p (mir l x)
  ...   | false | true = colored (insideStrip p (mir l p) x)
  ...   | false | false = colored (par p q (mir l p) x)
  row : List L → X → Evidence
  row [] x = missing
  row (l ∷ ls) x = merge (copy l x) (row ls x)
  outside : X → Evidence
  outside x with K.G.has K.T.poly x
  ... | true = missing
  ... | false = row K.T.hinges x
  extra : X → X → Evidence
  extra x y with eq x p | eq y p
  ... | true | _ = outside y
  ... | false | true = outside x
  ... | false | false = missing
  relation : X → X → Evidence
  relation x y = merge (K.relation x y) (extra x y)

module Root {X L : Set} (eq : X → X → Bool) (join : X → X → L)
  (mir : L → X → X) (metric par : X → X → X → X → Bool)
  (insideStrip : X → X → X → Bool) (p q : X) (rest : List X)
  (src : X → X → Evidence) where
  private module Base = I.Grow eq join mir metric
  open RootHinges eq join mir metric par insideStrip p q rest src (Base.lines q (Base.close rest p)) public

-- Projection is strictly between the end perpendiculars iff both inward
-- dot products are positive. Multiply by their homogeneous denominators
-- rather than assuming positive representatives.
open M using (Point; _+_; _*_)
inward : Point → Point → Point → Bool
inward a b x = B.lt (pos 0) ((B.dx a b * B.dx a x + B.dy a b * B.dy a x) * Point.w b * Point.w x)
strip : Point → Point → Point → Bool
strip a b x = C.and (inward a b x) (inward b a x)
module Chart = Root M.same M.join M.mirror I.sameLength B.parallel strip
module Peak = Chart M.p M.q M.rest I.S.source

defined : Point → Evidence → Bool
defined x (ev true false) = true
defined x (ev false true) = true
defined x (ev false false) = M.same x M.p
defined _ (ev true true) = false
rootComplete : M.all (λ x → defined x (Peak.relation M.p x)) M.expected ≡ true
rootComplete = refl
known : I.Audit.tally (λ a b → I.Audit.val {Point} (Peak.relation a b)) M.expected ≡ 61
known = refl

-- A length outside the support of all previous colored segments.
long-before : H.K.relation M.p (M.point 4 0) ≡ missing
long-before = refl
long-after : Peak.relation M.p (M.point 4 0) ≡ I.no
long-after = refl

module MovedSeed = I.Seed B.p′ B.q′ B.rest′
module Moved = Chart B.p′ B.q′ B.rest′ MovedSeed.source
placement : I.agrees M.expected Peak.relation (λ x y → Moved.relation (B.place x) (B.place y)) ≡ true
placement = refl
