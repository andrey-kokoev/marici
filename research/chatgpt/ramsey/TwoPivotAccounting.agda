{-# OPTIONS --cubical --safe #-}
module TwoPivotAccounting where

open import PivotBankEnumeration
open Banks
open import Agda.Builtin.Nat using (Nat; suc; _+_)
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import DiagonalQuota using (rs; local-cap; _≤_; z; s)
open import DiagonalIncidenceQuota using (Empty; absurd)

swap2 : ∀ {n} → Fin (suc (suc n)) → Fin (suc (suc n))
swap2 head = tail head
swap2 (tail head) = head
swap2 (tail (tail i)) = tail (tail i)
pres : ∀ {n} {i j : Fin (suc (suc n))} → Apart i j → Apart (swap2 i) (swap2 j)
pres {j = tail head} ht = th
pres {j = tail (tail j)} ht = tt ht
pres {i = tail head} th = ht
pres {i = tail (tail i)} th = tt th
pres (tt ht) = ht
pres (tt th) = th
pres (tt (tt p)) = tt (tt p)

bit : Bool → Nat
bit true = 1
bit false = 0
count : ∀ n → (Fin n → Bool) → Nat
count 0 f = 0
count (suc n) f = bit (f head) + count n (λ i → f (tail i))
rc : ∀ {n r b} (t : Split n r b) (f : Fin n → Bool) → (∀ i → f (L t i) ≡ true) → (∀ i → f (R t i) ≡ false) → r ≡ count n f
rc done f l r = refl
rc (left t) f l r rewrite l head | rc t (λ i → f (tail i)) (λ i → l (tail i)) r = refl
rc (right t) f l r rewrite r head = rc t (λ i → f (tail i)) l (λ i → r (tail i))
bc : ∀ {n r b} (t : Split n r b) (f : Fin n → Bool) → (∀ i → f (L t i) ≡ true) → (∀ i → f (R t i) ≡ false) → b ≡ count n (λ i → flip (f i))
bc done f l r = refl
bc (left t) f l r rewrite l head = bc t (λ i → f (tail i)) (λ i → l (tail i)) r
bc (right t) f l r rewrite r head | bc t (λ i → f (tail i)) l (λ i → r (tail i)) = refl
redCount : ∀ n f → r (partition n f) ≡ count n f
redCount n f = rc (split q) f (red q) (blue q) where q = partition n f
blueCount : ∀ n f → b (partition n f) ≡ count n (λ i → flip (f i))
blueCount n f = bc (split q) f (red q) (blue q) where q = partition n f
and : Bool → Bool → Bool
and true x = x
and false x = false
-- Split a marked set f into sites outside/inside the second set h.
splitCount : ∀ n (f h : Fin n → Bool) → count n (λ i → and (flip (h i)) (f i)) + count n (λ i → and (h i) (f i)) ≡ count n f
splitCount 0 f h = refl
splitCount (suc n) f h with h head | f head
... | true | true rewrite rs (count n (λ i → and (flip (h (tail i))) (f (tail i)))) (count n (λ i → and (h (tail i)) (f (tail i)))) | splitCount n (λ i → f (tail i)) (λ i → h (tail i)) = refl
... | true | false = splitCount n (λ i → f (tail i)) (λ i → h (tail i))
... | false | true rewrite splitCount n (λ i → f (tail i)) (λ i → h (tail i)) = refl
... | false | false = splitCount n (λ i → f (tail i)) (λ i → h (tail i))

seq : ∀ {a b c : Nat} → a ≡ b → b ≡ c → a ≡ c
seq refl q = q
up : ∀ {a b} → a ≡ b → suc a ≡ suc b
up refl = refl
panelSplit : ∀ n (f h : Fin n → Bool) → count n (λ i → and (f i) (h i)) + count n (λ i → and (f i) (flip (h i))) ≡ count n f
panelSplit 0 f h = refl
panelSplit (suc n) f h with f head | h head
... | false | _ = panelSplit n (λ i → f (tail i)) (λ i → h (tail i))
... | true | true = up (panelSplit n (λ i → f (tail i)) (λ i → h (tail i)))
... | true | false = seq (rs _ _) (up (panelSplit n (λ i → f (tail i)) (λ i → h (tail i))))

module Pair {n : Nat} (full : suc n ≡ 16) (g : Fin (suc (suc n)) → Fin (suc (suc n)) → Bool) (free : ∀ k → FourFree g k) (sym : At.Sym g free g)
            (upper : At.Bound g free) (pa : g head (tail head) ≡ true) where
  V = Fin (suc (suc n))
  g′ : V → V → Bool
  g′ i j = g (swap2 i) (swap2 j)
  lift : ∀ {k i j} → Edge g′ k i j → Edge g k (swap2 i) (swap2 j)
  lift (edge h e) = edge (pres h) e
  free′ : ∀ k → FourFree g′ k
  free′ k i j u v ij iu iv ju jv uv = free k _ _ _ _ (lift ij) (lift iu) (lift iv) (lift ju) (lift jv) (lift uv)
  module First = At.Capacity g free sym upper full
  module Second = At.Capacity g′ free′ (λ i j → sym (swap2 i) (swap2 j)) upper full
  p a : Fin n → Bool
  p i = g head (tail (tail i))
  a i = g (tail head) (tail (tail i))
  reverseRed : g (tail head) head ≡ true
  reverseRed rewrite sym (tail head) head = pa
  degree : suc (count n a) ≡ 8
  degree with Second.redSize
  ... | eq rewrite redCount (suc n) (λ i → g′ head (tail i)) | reverseRed = eq
  bank : count n (λ i → flip (p i)) ≡ 8
  bank with First.blueSize
  ... | eq rewrite blueCount (suc n) (λ i → g head (tail i)) | pa = eq
  internal = count n (λ i → and (p i) (a i))
  cross = count n (λ i → and (flip (p i)) (a i))
  degreeEq : cross + suc internal ≡ 8
  degreeEq = seq (rs cross internal) (seq (up (splitCount n a p)) degree)
  commonBlue = count n (λ i → and (flip (p i)) (flip (a i)))
  panelEq : cross + commonBlue ≡ 8
  panelEq = seq (panelSplit n (λ i → flip (p i)) a) bank
  rowBound : internal ≤ 3 → commonBlue ≤ 4
  rowBound = local-cap cross internal commonBlue degreeEq panelEq

  selected = partition n (λ i → and (p i) (a i))
  slot = L (split selected)
  vertex : Fin (r selected) → V
  vertex i = tail (tail (slot i))
  fstRed : ∀ x y → and x y ≡ true → x ≡ true
  fstRed true y e = refl
  fstRed false y ()
  sndRed : ∀ x y → and x y ≡ true → y ≡ true
  sndRed true y e = e
  sndRed false y ()
  edgeBlue : ∀ {i j} → Apart i j → Edge g false (vertex i) (vertex j)
  edgeBlue {i} {j} apart with g (vertex i) (vertex j) in eq
  ... | false = edge (tt (tt (keepL (split selected) apart))) eq
  ... | true = absurd (free true head (tail head) (vertex i) (vertex j) (edge ht pa)
    (edge ht (fstRed (p (slot i)) (a (slot i)) (red selected i))) (edge ht (fstRed (p (slot j)) (a (slot j)) (red selected j)))
    (edge (tt ht) (sndRed (p (slot i)) _ (red selected i))) (edge (tt ht) (sndRed (p (slot j)) _ (red selected j)))
    (edge (tt (tt (keepL (split selected) apart))) eq))
  cliqueCap : ∀ m (v : Fin m → V) → (∀ {i j} → Apart i j → Edge g false (v i) (v j)) → m ≤ 3
  cliqueCap 0 v links = z
  cliqueCap 1 v links = s z
  cliqueCap 2 v links = s (s z)
  cliqueCap 3 v links = s (s (s z))
  cliqueCap (suc (suc (suc (suc m)))) v links = absurd (free false
    (v head) (v (tail head)) (v (tail (tail head))) (v (tail (tail (tail head))))
    (links {head} {tail head} ht) (links {head} {tail (tail head)} ht) (links {head} {tail (tail (tail head))} ht)
    (links {tail head} {tail (tail head)} (tt ht)) (links {tail head} {tail (tail (tail head))} (tt ht))
    (links {tail (tail head)} {tail (tail (tail head))} (tt (tt ht))))
  internalCap : internal ≤ 3
  internalCap = carry (redCount n (λ i → and (p i) (a i))) (cliqueCap _ vertex edgeBlue) where
    carry : ∀ {i j} → i ≡ j → i ≤ 3 → j ≤ 3
    carry refl h = h
  commonBlueCap : commonBlue ≤ 4
  commonBlueCap = rowBound internalCap
