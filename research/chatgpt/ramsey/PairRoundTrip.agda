{-# OPTIONS --cubical --safe #-}
module PairRoundTrip where
open import FamilyGrowth
open import ContactDuality
open Both

-- A table answers whether a selected subset contains a Y pair. It has
-- no stored graph. Realization is a proof obligation, not an input to
-- either move. Marks are arbitrary data on the old positions.
Table : Shape → Set
Table n = Row n → Color
record Realizes {n} (g : Graph n) (P : Table n) : Set where
  constructor realizes
  field sound : ∀ z → same Y (P z) → Layer g Y twoSites z
        complete : ∀ z → Layer g Y twoSites z → same Y (P z)
open Realizes

truth : ∀ {A : Set} → Dec A → Color
truth (yes _) = Y
truth (no _) = N
readTruth : ∀ {A : Set} (d : Dec A) → same Y (truth d) → A
readTruth (yes p) _ = p
readTruth (no _) ()
writeTruth : ∀ {A : Set} (d : Dec A) → A → same Y (truth d)
writeTruth (yes _) _ = unit
writeTruth (no deny) p with deny p
... | ()

-- Every graph supplies at least one such table.
table : ∀ {n} → Graph n → Table n
table {n} g z = truth (cliqueDec g Y twoSites (In {n} z) (λ i → sameDec N (z i)))
canonical : ∀ {n} (g : Graph n) → Realizes g (table g)
canonical {n} g = realizes (λ z → readTruth (test z)) (λ z → writeTruth (test z)) where
  test : ∀ z → Dec (Layer g Y twoSites z)
  test = λ z → cliqueDec g Y twoSites (In {n} z) (λ i → sameDec N (z i))

-- Decide whether the selected old sites include a Y neighbor.
neighbor : ∀ n (x z : Row n) → Dec (Pick (Site n) (λ i → Both (In {n} z i) (same Y (x i))))
neighbor end x z = no (λ { (pick () _) })
neighbor (step n) x z with bothDec (sameDec N (z apex)) (sameDec Y (x apex))
... | yes p = yes (pick apex p)
... | no deny with neighbor n (λ i → x (old i)) (λ i → z (old i))
...   | yes (pick i p) = yes (pick (old i) p)
...   | no none = no λ { (pick apex p) → deny p ; (pick (old i) p) → none (pick i p) }

module MovePair (n : Shape) (M : Set) where
  open Slice n
  record Input : Set where
    constructor input
    field parent : Table n
          row : Row n
          marks : M
  record Output : Set where
    constructor output
    field child : Table (step n)
          marks : M
  restRow : Row (step n) → Row n
  restRow y i = y (old i)
  New : Row n → Row (step n) → Set
  New x y = Both (In {step n} y apex) (Pick (Site n) (λ i → Both (In {n} (restRow y) i) (same Y (x i))))
  newDec : ∀ x y → Dec (New x y)
  newDec x y = bothDec (sameDec N (y apex)) (neighbor n x (restRow y))
  decide : ∀ (P : Table n) (x : Row n) (y : Row (step n)) → Dec (Choice (same Y (P (restRow y))) (New x y))
  decide P x y with sameDec Y (P (restRow y))
  ... | yes q = yes (first q)
  ... | no deny with newDec x y
  ...   | yes q = yes (second q)
  ...   | no none = no λ { (first a) → deny a ; (second a) → none a }
  extend : Table n → Row n → Table (step n)
  extend P x y = truth (decide P x y)
  extract : Table (step n) → Row n
  extract H i = H (put N (singleton n i))
  restrict : Table (step n) → Table n
  restrict H z = H (put Y z)
  forwardPair : Input → Output
  forwardPair (input P x m) = output (extend P x) m
  reversePair : Output → Input
  reversePair (output H m) = input (restrict H) (extract H) m

  -- Exact pointwise equality of all entries, together with mark equality.
  SameInput : Input → Input → Set
  SameInput (input P x m) (input Q w l) = Both (∀ z → P z ≡ Q z) (Both (∀ i → x i ≡ w i) (m ≡ l))
  SameOutput : Output → Output → Set
  SameOutput (output P m) (output Q l) = Both (∀ z → P z ≡ Q z) (m ≡ l)
  exact : ∀ a b → (same Y a → same Y b) → (same Y b → same Y a) → a ≡ b
  exact Y Y f b = refl
  exact N N f b = refl
  exact Y N f b with f unit
  ... | ()
  exact N Y f b with b unit
  ... | ()
  uniqueTable : ∀ {g P Q} → Realizes {n = step n} g P → Realizes g Q → ∀ z → P z ≡ Q z
  uniqueTable {P = P} {Q} p q z = exact (P z) (Q z)
    (λ a → complete q z (sound p z a)) (λ a → complete p z (sound q z a))

  module Proof (g : Graph n) (x : Row n) where
    module G = Grow g x Y (step end)
    pull : ∀ H → Realizes (add g x) H → Realizes g (restrict H)
    pull H h = realizes (λ z p → G.remove z (sound h (put Y z) p))
      (λ z q → complete h (put Y z) (G.restore z q))
    contacts : ∀ H → Realizes (add g x) H → ∀ i → extract H i ≡ x i
    contacts H h i = exact (extract H i) (x i)
      (λ a → RowTest.readRow g x Y i (sound h (put N (singleton n i)) a))
      (λ e → complete h (put N (singleton n i)) (RowTest.writeRow g x Y i e))
    push : ∀ (P : Table n) (w : Row n) → Realizes g P → (∀ i → w i ≡ x i) → Realizes (add g x) (extend P w)
    push P w valid eq = realizes f b where
      move : ∀ a b → a ≡ b → same Y a → same Y b
      move a .a refl p = p
      rev : ∀ a b → a ≡ b → same Y b → same Y a
      rev a .a refl p = p
      f : ∀ y → same Y (extend P w y) → G.H y
      f y a with readTruth {A = Choice (same Y (P (restRow y))) (New w y)} (decide P w y) a
      ... | first p = G.join y (first (sound valid (restRow y) p))
      ... | second (both v (pick i (both z e))) = G.join y (second (both v
        (pick i (both (G.pack (restRow y) i (both z (move _ _ (eq i) e))) unit))))
      b : ∀ y → G.H y → same Y (extend P w y)
      b y q with G.split y q
      ... | first p = writeTruth (decide P w y) (first (complete valid (restRow y) p))
      ... | second (both v (pick i (both z _))) with G.unpack (restRow y) i z
      ...   | both a e = writeTruth (decide P w y) (second (both v (pick i (both a (rev _ _ (eq i) e)))))

    reverseForward : ∀ P m → Realizes g P → SameInput (reversePair (forwardPair (input P x m))) (input P x m)
    reverseForward P m p = both entries (both (contacts _ h) refl) where
      h = push P x p (λ i → refl)
      q = pull _ h
      entries : ∀ z → restrict (extend P x) z ≡ P z
      entries z = exact _ _ (λ a → complete p z (sound q z a)) (λ a → complete q z (sound p z a))
    forwardReverse : ∀ H m → Realizes (add g x) H → SameOutput (forwardPair (reversePair (output H m))) (output H m)
    forwardReverse H m h = both (uniqueTable (push (restrict H) (extract H) (pull H h) (contacts H h)) h) refl
