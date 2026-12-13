{-# OPTIONS --safe --without-K #-}
module MaximalInteraction where

open import DifferenceDuality
open import Agda.Builtin.Nat using () renaming (Nat to Shape; zero to end; suc to step)
open import Agda.Builtin.Equality using (_≡_; refl)

-- The second index counts coordinates outside the selected set I.
data Mask : Shape → Shape → Set where
  done : Mask end end
  outside : ∀ {n k} → Mask n k → Mask (step n) (step k)
  inside : ∀ {n k} → Mask n k → Mask (step n) k

-- For each outside assignment, sum all completions on I modulo two.
parity : ∀ {n k} → Mask n k → Table n → Table k
parity done f = f
parity (outside m) (fork a b) = fork (parity m a) (parity m b)
parity (inside m) (fork a b) = parity m (a + b)

-- Keep coefficient entries indexed by I union J, indexed now by J.
above : ∀ {n k} → Mask n k → Table n → Table k
above done f = f
above (outside m) (fork a b) = fork (above m a) (above m b)
above (inside m) (fork a b) = above m b

additive : ∀ {n k} (m : Mask n k) (a b : Table n) →
  above m (a + b) ≡ above m a + above m b
additive done a b = refl
additive (outside m) (fork a b) (fork c d) rewrite additive m a c | additive m b d = refl
additive (inside m) (fork a b) (fork c d) = additive m b d

restrict : ∀ {n k} (m : Mask n k) (f : Table n) →
  above m (M f) ≡ M (parity m f)
restrict done f = refl
restrict (outside m) (fork a b) rewrite additive m (M a) (M b)
  | restrict m a | restrict m b = refl
restrict (inside m) (fork a b) = move (linear a b) (restrict m (a + b)) where
  move : ∀ {x y z} → x ≡ y → above m x ≡ z → above m y ≡ z
  move refl h = h

Maximal OddEverywhere : ∀ {n k} → Mask n k → Table n → Set
Maximal {k = k} m f = above m (M f) ≡ origin k
OddEverywhere {k = k} m f = parity m f ≡ ones k

maximal : ∀ {n k} (m : Mask n k) (f : Table n) → OddEverywhere m f → Maximal m f
maximal {k = k} m f odd rewrite restrict m f | odd = atOrigin k

odd : ∀ {n k} (m : Mask n k) (f : Table n) → Maximal m f → OddEverywhere m f
odd {k = k} m f top = recover (parity m f) (restrict m f) top where
  recover : ∀ t {a} → a ≡ M t → a ≡ origin k → t ≡ ones k
  recover t refl h = equal (inverse t) (inverse (ones k)) where
    equal : ∀ {x y} → M (M t) ≡ x → M (M (ones k)) ≡ y → x ≡ y
    equal rewrite h | atOrigin k = common where
      common : ∀ {x y} → M (origin k) ≡ x → M (origin k) ≡ y → x ≡ y
      common refl refl = refl
