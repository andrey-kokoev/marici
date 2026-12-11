{-# OPTIONS --cubical --safe #-}
module EmptyFrameObstruction where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality

-- PG(2,2): a projective point (or dual line) has exactly one nonzero
-- homogeneous representative. List the seven in orbit order under T.
data V : Set where a b c d e f g : V
record Bits : Set where
  constructor triple
  field x y z : Bool
open Bits
vec : V → Bits
vec a = triple true false false
vec b = triple false true false
vec c = triple false false true
vec d = triple true true false
vec e = triple false true true
vec f = triple true true true
vec g = triple true false true
xor : Bool → Bool → Bool
xor false t = t
xor true false = true
xor true true = false
and : Bool → Bool → Bool
and true t = t
and false _ = false
dot : Bits → Bits → Bool
dot u v = xor (and (x u) (x v)) (xor (and (y u) (y v)) (and (z u) (z v)))
-- Incidence means dot = false. T and inverse transpose on covectors.
T D : Bits → Bits
T (triple x y z) = triple z (xor x z) y
D (triple x y z) = triple (xor x z) x y
turn dual : V → V
turn a = b
turn b = c
turn c = d
turn d = e
turn e = f
turn f = g
turn g = a
dual a = d
dual b = c
dual c = a
dual d = f
dual e = g
dual f = e
dual g = b
prev : V → V
prev a = g
prev b = a
prev c = b
prev d = c
prev e = d
prev f = e
prev g = f
all : (V → Bool) → Bool
all h = and (h a) (and (h b) (and (h c) (and (h d) (and (h e) (and (h f) (h g))))))
same : Bool → Bool → Bool
same true x = x
same false false = true
same false true = false
equal : Bits → Bits → Bool
equal u v = and (same (x u) (x v)) (and (same (y u) (y v)) (same (z u) (z v)))
coordinates : all (λ p → and (equal (vec (turn p)) (T (vec p))) (equal (vec (dual p)) (D (vec p)))) ≡ true
coordinates = refl
preserves : all (λ p → all (λ l → same (dot (vec p) (vec l)) (dot (vec (turn p)) (vec (dual l))))) ≡ true
preserves = refl
undoDual : V → V
undoDual a = c
undoDual b = g
undoDual c = b
undoDual d = a
undoDual e = f
undoDual f = d
undoDual g = e
inverseCheck : all (λ p → and (equal (vec (prev (turn p))) (vec p)) (and (equal (vec (turn (prev p))) (vec p)) (and (equal (vec (dual (undoDual p))) (vec p)) (equal (vec (undoDual (dual p))) (vec p))))) ≡ true
inverseCheck = refl

data Bottom : Set where
noFixed : (p : V) → turn p ≡ p → Bottom
noFixed a ()
noFixed b ()
noFixed c ()
noFixed d ()
noFixed e ()
noFixed f ()
noFixed g ()

-- The unique empty input is unchanged by every collineation. Naturality
-- for this one collineation alone already contradicts point selection.
data EmptyStage : Set where empty : EmptyStage
noNaturalPoint : (choose : EmptyStage → V) → ((s : EmptyStage) → turn (choose s) ≡ choose s) → Bottom
noNaturalPoint choose law = noFixed (choose empty) (law empty)
noNaturalRoot : ∀ {Output : Set} (root : Output → V) (move : Output → Output)
  → ((o : Output) → turn (root o) ≡ root (move o))
  → (o : Output) → move o ≡ o → Bottom
noNaturalRoot root move respects o invariant = noFixed (root o) (chain (respects o) (ap root invariant)) where
  ap : ∀ {S T : Set} {s t : S} (h : S → T) → s ≡ t → h s ≡ h t
  ap h refl = refl
  chain : ∀ {S : Set} {s t u : S} → s ≡ t → t ≡ u → s ≡ u
  chain refl q = q
