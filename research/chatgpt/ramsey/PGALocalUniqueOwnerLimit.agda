{-# OPTIONS --safe --cubical #-}
module PGALocalUniqueOwnerLimit where

-- Proof only. A selector must not use this test to generate a successor.
-- Label the five old sites in cyclic order of the marked color. A chord
-- has the opposite color. A fresh site can have zero or one marked-color
-- contact to the five; owner records that contact, NOT the fresh point.
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Sigma

data Site : Set where a b c d e : Site
data Owner : Set where none : Owner; one : Site → Owner
same : Site → Site → Bool
same a a = true
same b b = true
same c c = true
same d d = true
same e e = true
same _ _ = false
contact : Owner → Site → Bool
contact none _ = false
contact (one s) t = same s t

data Chord : Set where ac ce eb bd da : Chord
left right : Chord → Site
left ac = a
left ce = c
left eb = e
left bd = b
left da = d
right ac = c
right ce = e
right eb = b
right bd = d
right da = a
clear : Owner → Owner → Chord → Bool
clear x y k with contact x (left k) | contact x (right k) | contact y (left k) | contact y (right k)
... | false | false | false | false = true
... | _ | _ | _ | _ = false
-- Find an opposite old edge disjoint from both possible owners. This
-- bounded scan is in the proof, never in a move or relation writer.
pick : Owner → Owner → Chord
pick x y with clear x y ac
... | true = ac
... | false with clear x y ce
...   | true = ce
...   | false with clear x y eb
...     | true = eb
...     | false with clear x y bd
...       | true = bd
...       | false = da
cases : ∀ {P : Owner → Set} → P none → P (one a) → P (one b) → P (one c) → P (one d) → P (one e) → ∀ x → P x
cases z _ _ _ _ _ none = z
cases _ z _ _ _ _ (one a) = z
cases _ _ z _ _ _ (one b) = z
cases _ _ _ z _ _ (one c) = z
cases _ _ _ _ z _ (one d) = z
cases _ _ _ _ _ z (one e) = z
avoids : ∀ x y → clear x y (pick x y) ≡ true
avoids = cases (cases refl refl refl refl refl refl) (cases refl refl refl refl refl refl)
               (cases refl refl refl refl refl refl) (cases refl refl refl refl refl refl)
               (cases refl refl refl refl refl refl) (cases refl refl refl refl refl refl)

-- If the opposite color forbids a triangle, even ONE fresh site fails:
-- join it to both ends of the witness chord.
oppositeTriangle : ∀ x → Σ Chord (λ k → clear x x k ≡ true)
oppositeTriangle x = pick x x , avoids x x

-- Otherwise the marked color forbids a triangle and the opposite color
-- forbids a four-clique. ij,jk,ki say whether each new-new edge has the
-- marked color. Each constructor supplies the offending named vertices.
data Clash (i j k : Owner) (ij jk ki : Bool) : Set where
  triangleIJK : ij ≡ true → jk ≡ true → ki ≡ true → Clash i j k ij jk ki
  fourIJ : ij ≡ false → (t : Chord) → clear i j t ≡ true → Clash i j k ij jk ki
  fourJK : jk ≡ false → (t : Chord) → clear j k t ≡ true → Clash i j k ij jk ki
  fourKI : ki ≡ false → (t : Chord) → clear k i t ≡ true → Clash i j k ij jk ki
clash : ∀ i j k ij jk ki → Clash i j k ij jk ki
clash i j k false _ _ = fourIJ refl (pick i j) (avoids i j)
clash i j k true false _ = fourJK refl (pick j k) (avoids j k)
clash i j k true true false = fourKI refl (pick k i) (avoids k i)
clash i j k true true true = triangleIJK refl refl refl
