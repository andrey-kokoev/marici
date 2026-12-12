{-# OPTIONS --cubical --safe #-}
module FourRecovery where
open import ContactDuality
open Both

-- A labeled new four-clique is specified by its three old positions.
module Four {n} (g : Graph n) where
  Triangle : Color → Site n → Site n → Site n → Set
  Triangle c i j k = Both (Edge g c i j) (Both (Edge g c i k) (Edge g c j k))
  Record : Row n → Color → Site n → Site n → Site n → Set
  Record x c i j k = Both (Triangle c i j k)
    (Both (same c (x i)) (Both (same c (x j)) (same c (x k))))
  Included : Row n → Row n → Set
  Included x y = ∀ c i j k → Record x c i j k → Record y c i j k
  -- No changed contact may have an edge among the common c-neighbors.
  ClearLink : Row n → Row n → Set
  ClearLink x y = ∀ c i → same c (x i) → Not (same c (y i)) →
    ∀ j k → Triangle c i j k → same c (x j) → same c (x k) → Void
  necessaryLink : ∀ x y → Included x y → ClearLink x y
  necessaryLink x y inc c i a miss j k t b d = miss
    (fst (snd (inc c i j k (both t (both a (both b d))))))
  force : ∀ x y → ClearLink x y → ∀ c i j k → Record x c i j k → same c (y i)
  force x y clear c i j k (both t (both a (both b d))) with sameDec c (y i)
  ... | yes p = p
  ... | no deny with clear c i a deny j k t b d
  ...   | ()
  sufficientLink : ∀ x y → ClearLink x y → Included x y
  sufficientLink x y clear c i j k q@(both (both e (both f h)) (both a (both b d))) =
    both (fst q) (both (go i j k q) (both
      (go j i k (both (both (symmetric g c i j e) (both h f)) (both b (both a d))))
      (go k i j (both (both (symmetric g c i k f) (both (symmetric g c j k h) e)) (both d (both a b)))))) where
    go = force x y clear c
  Covered : Row n → Set
  Covered x = ∀ i → Pick Color λ c → Pick (Site n) λ j → Pick (Site n) λ k → Record x c i j k
  recoverFour : ∀ x y → Covered x → Included x y → ∀ i → x i ≡ y i
  recoverFour x y allSites inc i with allSites i
  ... | pick c (pick j (pick k q)) = agree c (x i) (y i) (fst (snd q)) (fst (snd (inc c i j k q))) where
    agree : ∀ c a b → same c a → same c b → a ≡ b
    agree Y Y Y _ _ = refl
    agree Y Y N _ ()
    agree Y N b ()
    agree N N N _ _ = refl
    agree N N Y _ ()
    agree N Y b ()
