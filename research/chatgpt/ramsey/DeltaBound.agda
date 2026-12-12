{-# OPTIONS --cubical --safe #-}
module DeltaBound where
open import Delta
open import ContactDuality
open Both

-- At every changed position i, each of the two old neighborhoods
-- avoids both boundary orders. The two rows need not differ only at i.
module Bound {n} (r : Rule) (g : Graph n) (x y : Row n) where
  open DeltaTest g
  Same = Both (Preserves x y) (Preserves y x)
  Safe : Site n → Color → Color → Set
  Safe i side c = Not (Clique (boundary r c) (Edge g side i) (Edge g c))
  own : Legal r g → ∀ i c → Safe i c c
  own legal i c q = legal c (pick i (both unit (Insert.mapP (Edge g c) All (boundary r c)
    {Edge g c i} {λ j → Both Unit (Edge g c i j)} (λ j e → both unit e) q)))
  cross : ∀ u v → Pass r g u → Preserves u v → ∀ i c → Changed u v c i → Safe i c (opp c)
  cross u v pass inc i c (both h miss) q = pass (opp c) (Insert.mapP (Edge g (opp c)) All
    (boundary r (opp c)) {Edge g c i} {λ j → same (opp c) (u j)} force q) where
    force : ∀ j → Edge g c i j → same (opp c) (u j)
    force j e = opposite c (u j) (λ a → miss (fst (snd (inc c i j (both e (both h a))))))
  bothSides : Legal r g → Pass r g x → Pass r g y → Same → ∀ i → Changed x y Y i →
    ∀ side c → Safe i side c
  bothSides legal px py eq i diff Y Y = own legal i Y
  bothSides legal px py eq i diff N N = own legal i N
  bothSides legal px py eq i diff Y N = cross x y px (fst eq) i Y diff
  bothSides legal px py eq i (both h miss) N Y = cross y x py (snd eq) i N
    (both (opposite Y (y i) miss) (exclusive Y (x i) h))
