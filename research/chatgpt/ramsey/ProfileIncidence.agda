{-# OPTIONS --cubical --safe #-}
module ProfileIncidence where
open import Agda.Builtin.Equality using (_≡_; refl)
open import ContactDuality using (Both; both; Pick; pick; Not)

-- The grade-one demand test after the empty core. No finiteness,
-- decidability or choice of representatives is needed for this step.
module Table (Row Col : Set) (hit : Row → Col → Set) where
  data Site : Set where
    left : Row → Site
    right : Col → Site

  data Empty : Set where
  Edge : Site → Site → Set
  Edge (left x) (right y) = hit x y
  Edge (right y) (left x) = hit x y
  Edge (left _) (left _) = Empty
  Edge (right _) (right _) = Empty

  triangle-free : ∀ a b c → Edge a b → Edge b c → Not (Edge c a)
  triangle-free (left _) (left _) _ ()
  triangle-free (right _) (right _) _ ()
  triangle-free (left _) (right _) (right _) _ ()
  triangle-free (right _) (left _) (left _) _ ()
  triangle-free (left _) (right _) (left _) _ _ ()
  triangle-free (right _) (left _) (right _) _ _ ()

  Demand = Site → Set
  Sub : Demand → Demand → Set
  Sub A B = ∀ i → A i → B i
  Pair : Row → Col → Demand
  Pair x y (left u) = u ≡ x
  Pair x y (right v) = v ≡ y
  Fails : Demand → Set
  Fails D = Pick Row (λ x → Pick Col (λ y → Both (hit x y) (Sub (Pair x y) D)))
  record Minimal (D : Demand) : Set₁ where
    constructor minimum
    field
      failure : Fails D
      least : ∀ E → Sub E D → Fails E → Sub D E

  exact : ∀ D → Minimal D → Pick Row (λ x → Pick Col (λ y →
          Both (hit x y) (Both (Sub (Pair x y) D) (Sub D (Pair x y)))))
  exact D (minimum (pick x (pick y (both h sub))) small) =
    pick x (pick y (both h (both sub (small (Pair x y) sub
      (pick x (pick y (both h (λ _ p → p))))))))

  realize : ∀ x y → hit x y → Minimal (Pair x y)
  realize x y h = minimum (pick x (pick y (both h (λ _ p → p)))) small where
    small : ∀ E → Sub E (Pair x y) → Fails E → Sub (Pair x y) E
    small E sub (pick u (pick v (both _ inc))) with sub (left u) (inc (left u) refl) | sub (right v) (inc (right v) refl)
    ... | refl | refl = inc

  recover : ∀ x y → Minimal (Pair x y) → hit x y
  recover x y (minimum (pick u (pick v (both h inc))) _) with inc (left u) refl | inc (right v) refl
  ... | refl | refl = h
