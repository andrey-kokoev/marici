{-# OPTIONS --cubical --safe #-}
module ProfileCounts where
open import ContactDuality using (Both; both; Choice; first; second; Not)
open import Agda.Builtin.Nat using (Nat; zero; suc)

module Counts (V : Set) where
  Labels = V → Set
  data History : Set₁ where
    stop : History
    add : Labels → History → History

  Sub : Labels → Labels → Set
  Sub A D = ∀ v → A v → D v
  Eligible : Labels → Labels → Labels → Set
  Eligible F D K = ∀ v → F v → Choice (D v) (K v)
  inside : Labels → Labels → Labels
  inside F K v = Both (F v) (K v)
  mandatory : Labels → Labels → Labels → Labels
  mandatory A F K v = Choice (A v) (Both (F v) (Not (K v)))

  -- At least j eligible occurrences. The same core may occur repeatedly.
  data Unit : Set where done : Unit
  data Empty : Set where
  Enough : Labels → Labels → Nat → History → Set
  Enough F D zero xs = Unit
  Enough F D (suc j) stop = Empty
  Enough F D (suc j) (add K xs) = Choice (Enough F D (suc j) xs)
    (Both (Eligible F D K) (Enough F D j xs))

  change : ∀ {F G D j xs} → (∀ K → Eligible F D K → Eligible G D K) →
           Enough F D j xs → Enough G D j xs
  change {j = zero} f e = done
  change {j = suc j} {stop} f ()
  change {j = suc j} {add K xs} f (first e) = first (change {j = suc j} {xs} f e)
  change {j = suc j} {add K xs} f (second (both ok e)) =
    second (both (f K ok) (change {j = j} {xs} f e))

  Hit : Labels → Labels → Nat → Labels → History → Set
  Hit A F j D xs = Both (Sub A D) (Enough F D j xs)

  consume : ∀ A F j D K xs → Hit A F (suc j) D (add K xs) →
    Choice (Hit A F (suc j) D xs) (Hit (mandatory A F K) (inside F K) j D xs)
  consume A F j D K xs (both inc (first e)) = first (both inc e)
  consume A F j D K xs (both inc (second (both ok e))) = second (both need
    (change {F} {inside F K} {D} {j} {xs} (λ L yes v → λ { (both fv _) → yes v fv }) e)) where
    need : Sub (mandatory A F K) D
    need v (first a) = inc v a
    need v (second (both fv no)) with ok v fv
    ... | first d = d
    ... | second k with no k
    ...   | ()

  restore : ∀ A F j D K xs → (∀ v → Choice (K v) (Not (K v))) →
    Choice (Hit A F (suc j) D xs) (Hit (mandatory A F K) (inside F K) j D xs) →
    Hit A F (suc j) D (add K xs)
  restore A F j D K xs dec (first (both inc e)) = both inc (first e)
  restore A F j D K xs dec (second (both inc e)) =
    both (λ v av → inc v (first av)) (second (both ok (change {inside F K} {F} {D} {j} {xs} transfer e))) where
    ok : Eligible F D K
    ok v fv with dec v
    ... | first k = second k
    ... | second no = first (inc v (second (both fv no)))
    transfer : ∀ L → Eligible (inside F K) D L → Eligible F D L
    transfer L yes v fv with ok v fv
    ... | first d = first d
    ... | second k = yes v (both fv k)
