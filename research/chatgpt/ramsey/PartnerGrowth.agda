{-# OPTIONS --cubical --safe #-}
module PartnerGrowth where
open import Forecast
open import Continuation using (module PartnerTest)
open Both

-- The first row x is fixed. y and z include their contacts with x.
-- The proposed mutual contact between y and z is c. A conflict either
-- existed on the old coordinates, or uses all three proposed sites.
module Growth {n} (r : Rule) (g : Graph n) (x : Row n)
              (y z : Row (step n)) (c : Color) where
  open Update r g x using (tail)
  module I = Insert (Edge g c) (λ i → same c (x i))
  module Before = PartnerTest r g (tail y)
  module After = PartnerTest r (add g x) y
  module First = PartnerTest r g x
  P = Update.Side.L r (add g x) y c z
  Old = Before.Shared c (tail z)
  Common : Site n → Set
  Common i = Both (P (old i)) (same c (x i))
  Extra = Both (P apex) (Clique (r c) Common (Edge g c))
  Cases = I.Either Old Extra
  split : After.Shared c z → Cases
  split = I.split (r c) P
  join : Cases → After.Shared c z
  join (I.left q) = liftClique {R = Edge g c} {S = Edge (add g x) c} old
    (λ i j e → e) (step (r c)) {λ i → P (old i)} {P} (λ i a → a) q
  join (I.right (both a q)) = pick apex (both a
    (liftClique {R = Edge g c} {S = Edge (add g x) c} old (λ i j e → e)
      (r c) {Common} {λ i → Both (P i) (Edge (add g x) c apex i)} (λ i b → b) q))

  -- For an already admitted y, z must be compatible with x and with
  -- the old part of y. Only the three-site obstruction remains to test.
  Filter = Both (First.Partner (z apex) (tail z)) (Before.Partner c (tail z))
  required : After.Partner c z → Both Filter (Not Extra)
  required (both ok safe) = both
    (both (First.unpack z ok) (both (fst (First.unpack z ok)) (λ q → safe (join (I.left q)))))
    (λ e → safe (join (I.right e)))
  sufficient : Both Filter (Not Extra) → After.Partner c z
  sufficient (both (both valid (both _ noOld)) noExtra) = both (First.fullPass z valid) clear where
    clear : Not (After.Shared c z)
    clear q with split q
    ... | I.left t = noOld t
    ... | I.right t = noExtra t

-- Compatibility can have loops. The clique definition permits a repeated
-- row exactly when there is a compatible contact from that row to itself.
Compatible : ∀ {n} → Rule → Graph n → Row n → Row n → Set
Compatible r g x y = Pick Color (λ c → PartnerTest.Partner r g x c y)

-- A legal extension projects to a clique of the same length on old rows.
-- This is only a necessary condition. It forgets constraints on triples.
project : ∀ {n} t r (g : Graph n) → E t r g → Clique t (Pass r g) (Compatible r g)
project end r g _ = unit
project {n} (step t) r g (pick x rest) = pick x (both
  (necessary {r = r} {g} {x} (prefixLegal t r (add g x) rest))
  (liftClique {R = Compatible r (add g x)} {S = Compatible r g}
    tail preserve t {Pass r (add g x)}
    {λ y → Both (Pass r g y) (Compatible r g x y)} allowed (project t r (add g x) rest))) where
  tail = Update.tail r g x
  preserve : ∀ y z → Compatible r (add g x) y z → Compatible r g (tail y) (tail z)
  preserve y z (pick c p) = pick c (snd (fst (Growth.required r g x y z c p)))
  allowed : ∀ y → Pass r (add g x) y → Both (Pass r g (tail y)) (Compatible r g x (tail y))
  allowed y ok with PartnerTest.unpack r g x y ok
  ... | partner = both (fst partner) (pick (y apex) partner)

exclude : ∀ {n} t r (g : Graph n) → Not (Clique t (Pass r g) (Compatible r g)) → Not (E t r g)
exclude t r g none e = none (project t r g e)

-- A cover by incompatible classes need not be a partition. Select any
-- class for each legal row. Every extension uses distinct class labels.
module Slots {n} (r : Rule) (g : Graph n) (Label : Set)
             (Member : Label → Row n → Set)
             (cover : ∀ x → Pass r g x → Pick Label (λ a → Member a x))
             (block : ∀ a x y → Member a x → Member a y → ∀ c → PartnerTest.Shared r g x c y) where
  Different : Label → Label → Set
  Different a b = Not (a ≡ b)
  assign : ∀ t (P : Row n → Set) (Q : Label → Set) →
    (∀ x → P x → Pass r g x) → (∀ a x → P x → Member a x → Q a) →
    Clique t P (Compatible r g) → Clique t Q Different
  assign end P Q legal allowed _ = unit
  assign (step t) P Q legal allowed (pick x (both p rest)) with cover x (legal x p)
  ... | pick a m = pick a (both (allowed a x p m)
    (assign t (λ y → Both (P y) (Compatible r g x y)) (λ b → Both (Q b) (Different a b))
      (λ y w → legal y (fst w)) nextLabel rest)) where
    nextLabel : ∀ b y → Both (P y) (Compatible r g x y) → Member b y → Both (Q b) (Different a b)
    nextLabel b y (both q (pick c (both _ free))) h = both (allowed b y q h)
      (λ { refl → free (block a x y m h c) })
  bound : ∀ t → E t r g → Clique t All Different
  bound t e = assign t (Pass r g) All (λ _ p → p) (λ _ _ _ _ → unit) (project t r g e)
