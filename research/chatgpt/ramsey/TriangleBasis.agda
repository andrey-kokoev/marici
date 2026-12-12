{-# OPTIONS --cubical --safe #-}
module TriangleBasis where
open import Forecast
open import Continuation using (module PartnerTest)
open Both

rule55 : Rule
rule55 _ = step (step end)

-- Support means the set of LEGAL old-coordinate rows extending a triangle.
-- The triangle may have many orderings. No counting relies on that order.
module Basis {n} (g : Graph n) where
  Valid = Pass rule55 g
  record Triangle (c : Color) : Set where
    constructor tri
    field i j k : Site n
          ij : Edge g c i j
          ik : Edge g c i k
          jk : Edge g c j k
  open Triangle
  Ext : ∀ {c} → Triangle c → Row n → Set
  Ext {c} t x = Both (same c (x (i t))) (Both (same c (x (j t))) (same c (x (k t))))
  Dominates : ∀ {c} → Triangle c → Triangle c → Set
  Dominates b t = ∀ x → Valid x → Ext t x → Ext b x
  Shared : Color → Row n → Row n → Set
  Shared c x y = PartnerTest.Shared rule55 g x c y
  unpack : ∀ c x y → Shared c x y → Pick (Triangle c) (λ t → Both (Ext t x) (Ext t y))
  unpack c x y (pick a (both (both u v) (pick b (both (both (both w z) e)
    (pick d (both (both (both (both l m) f) h) _)))))) =
    pick (tri a b d e f h) (both (both v (both z m)) (both u (both w l)))
  pack : ∀ c x y (t : Triangle c) → Ext t x → Ext t y → Shared c x y
  pack c x y (tri a b d e f h) (both v (both z m)) (both u (both w l)) =
    pick a (both (both u v) (pick b (both (both (both w z) e)
      (pick d (both (both (both (both l m) f) h) unit)))))

  module Reduce (c : Color) (Index : Set) (rep : Index → Triangle c) where
    Covers = ∀ t → Pick Index (λ a → Dominates (rep a) t)
    Block : Row n → Row n → Set
    Block x y = Pick Index (λ a → Both (Ext (rep a) x) (Ext (rep a) y))
    reduce : Covers → ∀ x y → Valid x → Valid y → Shared c x y → Block x y
    reduce cover x y vx vy q with unpack c x y q
    ... | pick t (both a b) with cover t
    ...   | pick u inc = pick u (both (inc x vx a) (inc y vy b))
    expand : ∀ x y → Block x y → Shared c x y
    expand x y (pick u (both a b)) = pack c x y (rep u) a b

    -- A disjunction forced by the old four-cliques, not an enumeration.
    Forced = ∀ y → Valid y → Pick Index (λ a → Ext (rep a) y)
    ContainsAll : Row n → Set
    ContainsAll x = ∀ a → Ext (rep a) x
    stop : Forced → ∀ x → ContainsAll x → ∀ y → Valid y → Shared c x y
    stop forced x all y vy with forced y vy
    ... | pick a h = pack c x y (rep a) (all a) h
    -- A single certificate rejects every row meeting its premises.
    prune : Forced → ∀ x → ContainsAll x → ∀ y → Not (PartnerTest.Partner rule55 g x c y)
    prune forced x all y (both vy free) = free (stop forced x all y vy)
