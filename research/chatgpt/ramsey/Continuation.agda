{-# OPTIONS --cubical --safe #-}
module Continuation where
open import Forecast
open Both

-- Fix the first row x. A candidate y has the old coordinates only.
-- The new bit c is separate, including when x and y coincide.
module PartnerTest {n} (r : Rule) (g : Graph n) (x : Row n) where
  open Update r g x using (put; tail)
  module Side = Update.Side r g x
  Shared : Color → Row n → Set
  Shared c y = Side.Link c y
  Partner : Color → Row n → Set
  Partner c y = Both (Pass r g y) (Not (Shared c y))
  unpack : ∀ z → Pass r (add g x) z → Partner (z apex) (tail z)
  unpack z pass = both (λ k q → pass k (Side.join k z (Insert.left q)))
    (λ q → pass (z apex) (Side.join (z apex) z (Insert.right (both (self (z apex)) q)))) where
      self : ∀ c → same c c
      self Y = unit
      self N = unit
  fullPass : ∀ z → Partner (z apex) (tail z) → Pass r (add g x) z
  fullPass z (both ok free) k q with Side.split k z q
  ... | Insert.left p = ok k p
  ... | Insert.right (both e p) = free (cast k (z apex) e p) where
    cast : ∀ a b → same a b → Shared a (tail z) → Shared b (tail z)
    cast Y Y _ t = t
    cast Y N ()
    cast N Y ()
    cast N N _ t = t

  pack : ∀ c y → Partner c y → Pass r (add g x) (put c y)
  pack c y = fullPass (put c y)

  Next = Pick Color (λ c → Pick (Row n) (Partner c))
  Trapped = ∀ y → Pass r g y → ∀ c → Shared c y
  cannot : Trapped → Not Next
  cannot block (pick c (pick y (both ok free))) = free (block y ok c)
  forced : Not Next → Trapped
  forced none y ok c with cliqueDec g c (step (r c)) (Side.L c y)
    (λ i → bothDec (sameDec c (y i)) (sameDec c (x i)))
  ... | yes q = q
  ... | no free with none (pick c (pick y (both ok free)))
  ...   | ()

  -- A smaller c-contact set can only remove shared obstructions.
  smaller : ∀ c y w → (∀ i → same c (w i) → same c (y i)) →
    Pass r g w → Partner c y → Partner c w
  smaller c y w sub ok p = both ok (λ q → snd p (Insert.mapP (Edge g c) All (step (r c))
    {Side.L c w} {Side.L c y} (λ i a → both (sub i (fst a)) (snd a)) q))

  -- Exact row round trips. The ordered graph and arbitrary marks are fixed.
  rowBack : ∀ c y → Both (put c y apex ≡ c) (∀ i → tail (put c y) i ≡ y i)
  rowBack c y = both refl (λ i → refl)
  rowAgain : ∀ z i → put (z apex) (tail z) i ≡ z i
  rowAgain z apex = refl
  rowAgain z (old i) = refl

module Horizon {n} (r : Rule) (g : Graph n) where
  Two = Pick (Row n) (λ x → Both (Pass r g x) (PartnerTest.Next r g x))
  readTwo : E (step (step end)) r g → Two
  readTwo (pick x (pick z child)) = pick x (both
    (necessary {r = r} {g} {x} (restrictLegal {r = r} {add g x} {z} child))
    (pick (z apex) (pick (Update.tail r g x z) (PartnerTest.unpack r g x z (necessary {r = r} {add g x} {z} child)))))
  buildTwo : Legal r g → Two → E (step (step end)) r g
  buildTwo legal (pick x (both ok (pick c (pick y p)))) = pick x (pick (Update.put r g x c y)
    (admit {r = r} {add g x} {Update.put r g x c y} (admit {r = r} {g} {x} legal ok) (PartnerTest.pack r g x c y p)))

-- Repeat on the updated graph, not the original compatibility relation.
-- Use the actual full row z so the next graph has exactly the original labels.
Look : ∀ {n} → Shape → Rule → Graph n → Set
Look end r g = Unit
Look {n} (step end) r g = Pick (Row n) (Pass r g)
Look {n} (step (step t)) r g = Pick (Row n) λ x → Both (Pass r g x)
  (Pick (Row (step n)) λ z → Both (PartnerTest.Partner r g x (z apex) (Update.tail r g x z))
    (Look t r (add (add g x) z)))
readLook : ∀ {n} t r (g : Graph n) → E t r g → Look t r g
readLook end r g legal = unit
readLook (step end) r g (pick x child) = pick x (necessary {r = r} {g} {x} child)
readLook (step (step t)) r g (pick x (pick z rest)) = pick x (both
  (necessary {r = r} {g} {x} (prefixLegal (step t) r (add g x) (pick z rest)))
  (pick z (both (PartnerTest.unpack r g x z (necessary {r = r} {add g x} {z} (prefixLegal t r (add (add g x) z) rest)))
    (readLook t r (add (add g x) z) rest))))
buildLook : ∀ {n} t r (g : Graph n) → Legal r g → Look t r g → E t r g
buildLook end r g legal _ = legal
buildLook (step end) r g legal (pick x ok) = pick x (admit {r = r} {g} {x} legal ok)
buildLook (step (step t)) r g legal (pick x (both ok (pick z (both p rest)))) =
  pick x (pick z (buildLook t r (add (add g x) z)
    (admit {r = r} {add g x} {z} (admit {r = r} {g} {x} legal ok) (PartnerTest.fullPass r g x z p)) rest))
