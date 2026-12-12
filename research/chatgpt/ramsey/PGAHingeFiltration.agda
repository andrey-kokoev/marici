{-# OPTIONS --safe --cubical #-}
module PGAHingeFiltration where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Nat using (Nat; suc)
open import PGAMonotoneGridJourney using (Path; module Grid)
open import PGAObservedGrid using (Level; one; two; three; four; module Test)
open import PGAAbstractJourney using (Plane; module Walk)
open import PGAGridFiltration using (Mask; live; level; module Run)
open import ReflectedPGACarrier using (and)
open import PGAPartnerClosure using (not)

-- Fixed ambient frame, not a blind ascent. Construct the ambient graph
-- by PGA reflection and deduction, not by a fitted pair table. The two
-- flags below are prescribed geometric data, not outputs of a clique search.
module Frame (π : Plane) (p q : Plane.Point π) (hand : Bool) where
  open Plane π
  module W = Walk π
  module T = Test π
  near = turn hand p q
  far = turn (not hand) q p
  r = midpoint q far
  s = midpoint far near
  a = near
  rest = r ∷ s ∷ a ∷ []
  poly = p ∷ q ∷ rest
  reflect : Point → Point → Point → Point
  reflect = λ x y → mirror (join x y)
  carrier = W.unique (W.images poly (W.G.lines q (W.G.close rest p)))
  relation = W.reflectedRelation p q rest (W.polygonRelation p q rest (W.segmentRel p q))
  redTip = reflect a p r
  blueTip = reflect r s p
  red8 = p ∷ q ∷ r ∷ s ∷ a ∷ redTip ∷ reflect r s a ∷ reflect q r a ∷ []
  blue8 = p ∷ q ∷ r ∷ s ∷ a ∷ reflect s a r ∷ reflect q r s ∷ blueTip ∷ []
  flag : List Point → List Point → Level → Point → Bool
  flag _ _ one _ = false
  flag tri eight two x = and (W.G.has tri x) (W.G.has eight x)
  flag _ eight three x = W.G.has eight x
  flag _ _ four _ = true
  red = flag (p ∷ r ∷ redTip ∷ []) red8
  blue = flag (p ∷ q ∷ blueTip ∷ []) blue8
  member : Level → Level → Point → Bool
  member i j x = and (red i x) (blue j x)
  module Journey = Run carrier member

  larger : ∀ tri eight i x → flag tri eight (level i) x ≡ true → flag tri eight (level (suc i)) x ≡ true
  larger tri eight 0 x ()
  larger tri eight 1 x ok with W.G.has tri x
  ... | true = ok
  ... | false with ok
  ...   | ()
  larger tri eight 2 x ok = refl
  larger tri eight (suc (suc (suc _))) x ok = ok
  combine : ∀ {a b c d} → (a ≡ true → c ≡ true) → (b ≡ true → d ≡ true) → and a b ≡ true → and c d ≡ true
  combine {false} f g ()
  combine {true} f g ok rewrite f refl = g ok
  east-retains : ∀ (i j : Nat) → PGAGridFiltration.Sub (live (Journey.cell i j)) (live (Journey.cell (suc i) j))
  east-retains i j = Journey.retained _ _ _ _ (λ x → combine {red (level i) x} {blue (level j) x} {red (level (suc i)) x} {blue (level j) x} (larger _ red8 i x) (λ b → b)) carrier
  north-retains : ∀ (i j : Nat) → PGAGridFiltration.Sub (live (Journey.cell i j)) (live (Journey.cell i (suc j)))
  north-retains i j = Journey.retained _ _ _ _ (λ x → combine {red (level i) x} {blue (level j) x} {red (level i) x} {blue (level (suc j)) x} (λ b → b) (larger _ blue8 j x)) carrier
  view : Mask carrier → W.State
  view m with live m
  ... | [] = W.start
  ... | x ∷ [] = W.state W.bare (x ∷ []) (W.restrict (x ∷ []) relation)
  ... | x ∷ y ∷ zs = W.state (W.arc x y) (x ∷ y ∷ zs) (W.restrict (x ∷ y ∷ zs) relation)
  Check : Level → Level → Set
  Check = λ i j → T.check i j (view (Journey.flags i j carrier)) ≡ true

  -- Recover the live bits from the supplied state, not from a path index.
  encode : List Point → (xs : List Point) → Mask xs
  encode ys [] = PGAGridFiltration.nil
  encode ys (x ∷ xs) = PGAGridFiltration.bit (W.G.has ys x) (encode ys xs)
  readMask : W.State → Mask carrier
  readMask t = encode (W.State.sites t) carrier
  Faithful : Level → Level → Set
  Faithful i j = readMask (view (Journey.flags i j carrier)) ≡ Journey.flags i j carrier
  edit : Mask carrier → Mask carrier → W.State → W.State
  edit a b t = view (Journey.move a b (readMask t))

  module Actual (checked : ∀ i j → Check i j) (readable : ∀ i j → Faithful i j)
    (initial : view (Journey.cell 0 0) ≡ W.start) where
    module G = Grid π
    cell = Journey.cell
    good : Nat → Nat → W.State → Set
    good i j t = t ≡ view (cell i j)
    reverse : ∀ {A : Set} {x y : A} → x ≡ y → y ≡ x
    reverse refl = refl
    update : ∀ i j k l {t} → good i j t → good k l (edit (cell i j) (cell k l) t)
    update i j k l refl rewrite readable (level i) (level j) | Journey.exact (cell i j) (cell k l) = refl
    cancel : ∀ i j k l {t} → good i j t → edit (cell k l) (cell i j) (edit (cell i j) (cell k l) t) ≡ t
    cancel i j k l refl = update k l i j (update i j k l refl)
    moves : G.Moves
    moves = record { Valid = good ; seed = reverse initial
      ; E = λ i j → edit (cell i j) (cell (suc i) j) ; N = λ i j → edit (cell i j) (cell i (suc j))
      ; undoE = λ i j → edit (cell (suc i) j) (cell i j) ; undoN = λ i j → edit (cell i (suc j)) (cell i j)
      ; stepE = λ {i j} → update i j (suc i) j ; stepN = λ {i j} → update i j i (suc j)
      ; cutE = λ {i j} → cancel i j (suc i) j ; cutN = λ {i j} → cancel i j i (suc j) }
    module Exec = G.Run moves
    audit : ∀ {i j} (path : Path i j) → T.check (level i) (level j) (Exec.up path W.start) ≡ true
    audit {i} {j} path rewrite Exec.valid path = checked (level i) (level j)
    open Exec public using (twice)


