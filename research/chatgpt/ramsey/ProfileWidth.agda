{-# OPTIONS --cubical --safe #-}
module ProfileWidth where
open import ContactDuality using (Both; both; Choice; first; second; Not; Pick; pick)

-- Adjacent coordinate cuts. A deletion affects the prefix or the suffix.
-- The two factors share the chosen undeleted test, not a deletion index.
module Cut (P S R : Set) (dropP : P → P → Set) (dropS : S → S → Set)
           (hit : R → P → S → Set) where
  Failure : P → S → Set
  Failure p s = Pick R (λ r → hit r p s)
  Smaller : P → S → Set
  Smaller p s = Choice (Pick P (λ q → Both (dropP p q) (Failure q s)))
                       (Pick S (λ t → Both (dropS s t) (Failure p t)))
  Local : R → P → S → Set
  Local r p s = Choice (Pick P (λ q → Both (dropP p q) (hit r q s)))
                       (Pick S (λ t → Both (dropS s t) (hit r p t)))
  split : ∀ p s → Smaller p s → Pick R (λ r → Local r p s)
  split p s (first (pick q (both d (pick r h)))) = pick r (first (pick q (both d h)))
  split p s (second (pick t (both d (pick r h)))) = pick r (second (pick t (both d h)))
  join : ∀ p s → Pick R (λ r → Local r p s) → Smaller p s
  join p s (pick r (first (pick q (both d h)))) = first (pick q (both d (pick r h)))
  join p s (pick r (second (pick t (both d h)))) = second (pick t (both d (pick r h)))

  -- A local minimal witness must also pass all other rules' deletion tests.
  Global : P → S → Set
  Global p s = Both (Failure p s) (Not (Smaller p s))
  Filtered : P → S → Set
  Filtered p s = Both (Pick R (λ r → Both (hit r p s) (Not (Local r p s))))
                       (∀ r → Not (Local r p s))
  project : ∀ p s → Global p s → Filtered p s
  project p s (both (pick r h) no) = both (pick r (both h clean))
    (λ i x → no (join p s (pick i x))) where
    clean : Not (Local r p s)
    clean x = no (join p s (pick r x))
  realize : ∀ p s → Filtered p s → Global p s
  realize p s (both (pick r (both h _)) clean) = both (pick r h) reject where
    reject : Not (Smaller p s)
    reject x with split p s x
    ... | pick i y = clean i y
