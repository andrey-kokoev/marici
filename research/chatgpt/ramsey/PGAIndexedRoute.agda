{-# OPTIONS --safe --cubical #-}
module PGAIndexedRoute where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Nat using (Nat; zero; suc)
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane; module Walk)
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGAObservedGrid using (Level; one; two; three; four; module Test)
import PGAOffDiagonalDeduction as Mid
import PGAOffDiagonalFinish as End

-- Absolute audit index from the increment count. No default at larger indices.
level : Nat → Maybe Level
level 0 = just one
level 1 = just two
level 2 = just three
level 3 = just four
level _ = nothing

data Axis : Set where E N : Axis

module Protocol (π : Plane) (u v : Plane.Point π) (h : Bool) where
  module W = Walk π
  module F = W.Frame u v h
  module T = Test π
  State = W.State
  Step = State → Maybe State
  bind = F.bind
  stayEmpty : Step
  stayEmpty s@(W.state W.bare [] _) = just s
  stayEmpty _ = nothing
  stop : Step
  stop _ = nothing

  -- Indices are those of the lower end of an edge, in both directions.
  -- Explicit partial operations: an unimplemented move must fail.
  push pop : Axis → Nat → Nat → Step
  push E _ 0 = stayEmpty
  push N 0 _ = stayEmpty
  push E 0 1 = F.up
  push N 1 0 = F.up
  push E 1 1 = F.up
  push N 2 1 = F.up
  push E 2 2 = Mid.Edge.grow π
  push N 3 2 = End.Edge.grow π
  push _ _ _ = stop
  pop E _ 0 = stayEmpty
  pop N 0 _ = stayEmpty
  pop E 0 1 = F.down
  pop N 1 0 = F.down
  pop E 1 1 = F.down
  -- F.down restricts the pentagon relation. That is enough for the
  -- next cut, but not definitionally the original segment relation.
  -- Read the mark and validate both ordered sites and their colors
  -- before returning the canonical segment state.
  pop N 2 1 = λ t → bind segment (F.down t) where
    segment : Step
    segment (W.state (W.arc p q) (x ∷ y ∷ []) r) with ok where
      open import ReflectedPGACarrier using (and)
      open import PGAInheritedRelation using (sameE)
      open import PGAMarkedReflection using (all)
      xs = x ∷ y ∷ []
      ok = and (and (Plane.same π p x) (Plane.same π q y)) (all (λ a → all (λ b → sameE (r a b) (W.segmentRel p q a b)) xs) xs)
    ... | true = just (W.state (W.arc p q) (p ∷ q ∷ []) (W.segmentRel p q))
    ... | false = nothing
    segment _ = nothing
  pop E 2 2 = Mid.Edge.cut π
  pop N 3 2 = End.Edge.cut π
  pop _ _ _ = stop

  audit : Nat → Nat → State → Bool
  audit i j s with level i | level j
  ... | just a | just b = T.check a b s
  ... | _ | _ = false
  advance retreat : ∀ {i j} → Path i j → Maybe State → Maybe State
  advance start s = s
  advance (east {i} {j} p) s = bind (push E i j) (advance p s)
  advance (north {i} {j} p) s = bind (push N i j) (advance p s)
  retreat start s = s
  retreat (east {i} {j} p) s = retreat p (bind (pop E i j) s)
  retreat (north {i} {j} p) s = retreat p (bind (pop N i j) s)
  tour : ∀ {i j} → Path i j → Maybe State → Maybe State
  tour p s = retreat p (advance p s)

  -- A certificate is tied to the actual operations, actual start, every
  -- intermediate audit, and the exact ordered parent (not any legal parent).
  data Checked : ∀ {i j} → Path i j → State → Set where
    seed : audit 0 0 W.start ≡ true → Checked start W.start
    e : ∀ {i j p s t} → Checked {i} {j} p s → push E i j s ≡ just t →
        audit (suc i) j t ≡ true → pop E i j t ≡ just s → Checked (east p) t
    n : ∀ {i j p s t} → Checked {i} {j} p s → push N i j s ≡ just t →
        audit i (suc j) t ≡ true → pop N i j t ≡ just s → Checked (north p) t

  eq-map : ∀ {A B : Set} (f : A → B) {x y} → x ≡ y → f x ≡ f y
  eq-map f refl = refl
  then-eq : ∀ {A : Set} {x y z : A} → x ≡ y → y ≡ z → x ≡ z
  then-eq refl b = b
  begin = just W.start
  up-ok : ∀ {i j p s} → Checked {i} {j} p s → advance p begin ≡ just s
  up-ok (seed _) = refl
  up-ok (e {i} {j} prev step _ _) = then-eq (eq-map (bind (push E i j)) (up-ok prev)) step
  up-ok (n {i} {j} prev step _ _) = then-eq (eq-map (bind (push N i j)) (up-ok prev)) step
  down-ok : ∀ {i j p s} → Checked {i} {j} p s → retreat p (just s) ≡ begin
  down-ok (seed _) = refl
  down-ok (e {p = p} prev _ _ cut) = then-eq (eq-map (retreat p) cut) (down-ok prev)
  down-ok (n {p = p} prev _ _ cut) = then-eq (eq-map (retreat p) cut) (down-ok prev)
  once : ∀ {i j p s} → Checked {i} {j} p s → tour p begin ≡ begin
  once {p = p} c = then-eq (eq-map (retreat p) (up-ok c)) (down-ok c)
  twice : ∀ {p q : Path 3 3} {s t} → Checked p s → Checked q t → tour q (tour p begin) ≡ begin
  twice {q = q} c d = then-eq (eq-map (tour q) (once c)) (once d)
  endpoint : ∀ {p : Path 3 3} {s} → Checked p s → T.check four four s ≡ true
  endpoint (e _ _ ok _) = ok
  endpoint (n _ _ ok _) = ok
