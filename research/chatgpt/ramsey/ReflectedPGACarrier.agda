{-# OPTIONS --safe --cubical #-}
module ReflectedPGACarrier where

-- Site-support part of the pentagon step, in the directed mark's affine chart.
-- p=(0,0), q=(2,0); positive y is the occupied side. Coordinates are signed.
-- Predicate pullback under an involution needs no list of sites or inverse search.
open import Agda.Builtin.Int using (Int; pos; negsuc)
open import Agda.Builtin.Nat using (Nat; zero; suc; _==_)
open import Agda.Builtin.Bool using (Bool; true; false)
open import Agda.Builtin.Equality using (_≡_; refl)


SiteSet = Int → Int → Bool
or and : Bool → Bool → Bool
or true _ = true
or false b = b
and true b = b
and false _ = false

eq : Int → Int → Bool
eq (pos i) (pos j) = i == j
eq (negsuc i) (negsuc j) = i == j
eq _ _ = false
neg inc : Int → Int
neg (pos zero) = pos 0
neg (pos (suc n)) = negsuc n
neg (negsuc n) = pos (suc n)
inc (pos n) = pos (suc n)
inc (negsuc zero) = pos 0
inc (negsuc (suc n)) = negsuc n
subFrom : Nat → Int → Int
subFrom zero z = neg z
subFrom (suc n) z = inc (subFrom n z)

at : Nat → Nat → SiteSet
at i j x y = and (eq x (pos i)) (eq y (pos j))
seed : SiteSet
seed x y = or (at 0 0 x y) (or (at 2 0 x y) (or (at 2 1 x y) (or (at 1 2 x y) (at 0 2 x y))))

grow : SiteSet → SiteSet
grow t x y = or (t x y) (or (t (subFrom 4 x) y)          -- QR: x=2
              (or (t (subFrom 3 y) (subFrom 3 x))         -- RS: x+y=3
              (or (t x (subFrom 4 y)) (t (neg x) y))))    -- SA: y=2; AP: x=0

-- Intersect the two end perpendiculars with the positive strip of mark width.
-- On the bisector, test the foot on the root perpendicular at the same height.
-- This inverse uses the input predicate; it cannot regenerate an absent site.
cut : SiteSet → SiteSet
cut t x y = and mask (t x y) where
  strip = or (eq y (pos 1)) (eq y (pos 2))
  mask = or (at 0 0 x y) (or (at 2 0 x y)
    (or (and (or (eq x (pos 0)) (eq x (pos 2))) strip)
        (and (eq x (pos 1)) (and strip (t (pos 0) y)))))

-- Exhaustive finite proof for the cut. Its mask rejects all coordinates
-- outside 0..2 by definition; the peak need not be bounded or enumerated.
recover : ∀ x y → cut (grow seed) x y ≡ seed x y
recover (pos zero) (pos zero) = refl
recover (pos zero) (pos (suc zero)) = refl
recover (pos zero) (pos (suc (suc zero))) = refl
recover (pos zero) (pos (suc (suc (suc _)))) = refl
recover (pos zero) (negsuc _) = refl
recover (pos (suc zero)) (pos zero) = refl
recover (pos (suc zero)) (pos (suc zero)) = refl
recover (pos (suc zero)) (pos (suc (suc zero))) = refl
recover (pos (suc zero)) (pos (suc (suc (suc _)))) = refl
recover (pos (suc zero)) (negsuc _) = refl
recover (pos (suc (suc zero))) (pos zero) = refl
recover (pos (suc (suc zero))) (pos (suc zero)) = refl
recover (pos (suc (suc zero))) (pos (suc (suc zero))) = refl
recover (pos (suc (suc zero))) (pos (suc (suc (suc _)))) = refl
recover (pos (suc (suc zero))) (negsuc _) = refl
recover (pos (suc (suc (suc _)))) _ = refl
recover (negsuc _) _ = refl

infix 2 _≈_
_≈_ : SiteSet → SiteSet → Set
f ≈ g = ∀ x y → f x y ≡ g x y

grow-cong : ∀ {f g} → f ≈ g → grow f ≈ grow g
grow-cong h x y rewrite h x y | h (subFrom 4 x) y | h (subFrom 3 y) (subFrom 3 x) | h x (subFrom 4 y) | h (neg x) y = refl
cut-cong : ∀ {f g} → f ≈ g → cut f ≈ cut g
cut-cong h x y rewrite h x y | h (pos 0) y = refl

peak = grow seed
rebuild : grow (cut peak) ≈ peak
rebuild = grow-cong {f = cut peak} {g = seed} recover

compose : ∀ {f g h} → f ≈ g → g ≈ h → f ≈ h
compose a b x y rewrite a x y = b x y

double-from-seed : cut (grow (cut (grow seed))) ≈ seed
double-from-seed = compose {g = cut peak} (cut-cong {f = grow (cut peak)} {g = peak} rebuild) recover

double-from-peak : grow (cut (grow (cut peak))) ≈ peak
double-from-peak = grow-cong {f = cut (grow (cut peak))} {g = seed} double-from-seed
