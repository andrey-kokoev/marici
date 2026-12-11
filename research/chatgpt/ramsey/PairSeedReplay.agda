{-# OPTIONS --cubical --safe #-}
module PairSeedReplay where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P

-- Literal old / own-arm / hub policy, with the old coloring retained.
data Lift (X : Set) : Set where
  old arm : X → Lift X
  hub : Lift X

replay : ∀ {X} → (X → X → Bool) → (X → X → Bool) → Lift X → Lift X → Bool
replay r eq (old i) (old j) = r i j
replay r eq (old i) (arm j) = eq i j
replay r eq (arm i) (old j) = eq i j
replay r eq (arm _) hub = true
replay r eq hub (arm _) = true
replay _ _ _ _ = false

-- Audit that this really is the source rule on the original endpoints.
embed : P.Vertex → Lift P.End
embed (P.old i) = old i
embed (P.arm i) = arm i
embed P.hub = hub
base = replay (λ i j → P.same (P.other i) j) P.same
agrees : ∀ x y → base (embed x) (embed y) ≡ P.edge x y
agrees (P.old i) (P.old j) = refl
agrees (P.old i) (P.arm j) = refl
agrees (P.old i) P.hub = refl
agrees (P.arm i) (P.old j) = refl
agrees (P.arm i) (P.arm j) = refl
agrees (P.arm i) P.hub = refl
agrees P.hub (P.old j) = refl
agrees P.hub (P.arm j) = refl
agrees P.hub P.hub = refl

-- A tetrahedron is indexed by named corners, not by a cardinality.
data Corner : Set where A B C D : Corner
data Void : Set where
record BlueTetra {Y : Set} (r : Y → Y → Bool) : Set where
  field point : Corner → Y
        faithful : ∀ {u v} → point u ≡ point v → u ≡ v
        blue : ∀ u v → (u ≡ v → Void) → r (point u) (point v) ≡ false

stall : ∀ {X} (r eq : X → X → Bool) (f : Corner → X) →
  (∀ {u v} → f u ≡ f v → u ≡ v) → BlueTetra (replay r eq)
stall {X} r eq f inj = record { point = λ u → arm (f u) ; faithful = λ e → inj (project e) ; blue = λ _ _ _ → refl } where
  owner : Lift X → X
  owner (old x) = x
  owner (arm x) = x
  owner hub = f A
  project : ∀ {a b} → a ≡ b → owner a ≡ owner b
  project refl = refl

-- Use actual retained roles of the previous output; no assumed embedding.
role : Corner → P.Vertex
role A = P.old P.left
role B = P.old P.right
role C = P.arm P.left
role D = P.hub
readRole : P.Vertex → Corner
readRole (P.old P.left) = A
readRole (P.old P.right) = B
readRole (P.arm _) = C
readRole P.hub = D
back : ∀ u → readRole (role u) ≡ u
back A = refl
back B = refl
back C = refl
back D = refl
faith : ∀ {u v} → role u ≡ role v → u ≡ v
faith {u} {v} e = finish (back u) (back v) (cong readRole e) where
  finish : ∀ {a b x y : Corner} → a ≡ x → b ≡ y → a ≡ b → x ≡ y
  finish refl refl h = h
  cong : ∀ {X Y : Set} (f : X → Y) {a b} → a ≡ b → f a ≡ f b
  cong f refl = refl

failedReplay : ∀ eq → BlueTetra (replay P.edge eq)
failedReplay eq = stall P.edge eq role faith
