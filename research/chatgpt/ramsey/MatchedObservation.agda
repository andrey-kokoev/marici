{-# OPTIONS --cubical --safe #-}
module MatchedObservation where

open import Contact using (Not; Void; _≡_; refl)

data Either (A B : Set) : Set where
  first : A → Either A B
  second : B → Either A B

-- Index i stands for a matched pair L_i,R_i. E i j is a Y edge L_i R_j.
-- The finite search parameter decides if a selected left site is adjacent
-- to a given right site. No enumeration of rows is required.
module Pairs (I : Set) (E : I → I → Set) (diag : ∀ i → E i i) where
  Safe : (I → Set) → (I → Set) → Set
  Safe A B = ∀ i j → A i → B j → Not (E i j)

  record Avoid (A B : I → Set) : Set₁ where
    field
      L R : I → Set
      total : ∀ i → Either (L i) (R i)
      independent : Safe L R
      missL : ∀ i → A i → Not (L i)
      missR : ∀ i → B i → Not (R i)

  Dec : (I → Set) → Set
  Dec A = ∀ i → Either (A i) (Not (A i))

  Closed : Set₁
  Closed = ∀ A B → Dec A → Safe A B → Avoid A B

  data Near (A : I → Set) (j : I) : Set where
    near : ∀ i → A i → E i j → Near A j

  build : (∀ i j → E i j → E j i) → (∀ i j k → E i j → E j k → E i k) →
    (∀ A → Dec A → Dec (Near A)) → Closed
  build sym trans decide A B dec safe = record
    { L = λ i → Not (Near A i)
    ; R = Near A
    ; total = choose
    ; independent = apart
    ; missL = λ i a no → no (near i a (diag i))
    ; missR = miss
    } where
    choose : ∀ i → Either (Not (Near A i)) (Near A i)
    choose i with decide A dec i
    ... | first n = second n
    ... | second no = first no
    apart : Safe (λ i → Not (Near A i)) (Near A)
    apart i j no (near k a kj) ij = no (near k a (trans k j i kj (sym i j ij)))
    miss : ∀ j → B j → Not (Near A j)
    miss j b (near i a ij) = safe i j a b ij

  -- In an independent transversal, choosing L_i forces L_j along E i j.
  open Avoid
  force : ∀ {A B} (d : Avoid A B) i j → E i j → L d i → L d j
  force d i j edge li with total d j
  ... | first lj = lj
  ... | second rj with independent d i j li rj edge
  ...   | ()

  -- For a safe probe, no avoiding maximum N-clique exists exactly
  -- when a path from B reaches A (given decidable finite searches).
  data Reach (B : I → Set) : I → Set where
    start : ∀ i → B i → Reach B i
    step : ∀ i j → Reach B i → E i j → Reach B j

  forced : ∀ {A B} (d : Avoid A B) i → Reach B i → L d i
  forced d j (step i .j p e) = force d i j e (forced d i p)
  forced d i (start .i b) with total d i
  ... | first l = l
  ... | second r with missR d i b r
  ...   | ()

  avoidPath : ∀ {A B} (d : Avoid A B) i → A i → Not (Reach B i)
  avoidPath d i a p = missL d i a (forced d i p)

  cut : ∀ A B → Dec (Reach B) → (∀ i → A i → Not (Reach B i)) → Avoid A B
  cut A B dec disjoint = record
    { L = Reach B
    ; R = λ i → Not (Reach B i)
    ; total = dec
    ; independent = λ i j p no e → no (step i j p e)
    ; missL = disjoint
    ; missR = λ i b no → no (start i b)
    }

  One : I → I → Set
  One i j = i ≡ j

  probe : ∀ i j → Not (E i j) → Safe (One i) (One j)
  probe i j absent .i .j refl refl = absent

  follow : ∀ i j → (d : Avoid (One i) (One j)) → Not (L d j → L d i)
  follow i j d path with total d j
  ... | first lj = missL d i refl (path lj)
  ... | second rj with missR d j refl rj
  ...   | ()

  asymmetric : ∀ i j → E j i → Avoid (One i) (One j) → Void
  asymmetric i j ji d = follow i j d (force d j i ji)

  gap : ∀ i j k → E k j → E j i → Avoid (One i) (One k) → Void
  gap i j k kj ji d = follow i k d (λ lk → force d j i ji (force d k j kj lk))

  module Converse (decEq : ∀ i → Dec (One i)) (edge : ∀ i → Dec (E i)) (c : Closed) where
    symmetry : ∀ i j → E j i → E i j
    symmetry i j ji with edge i j
    ... | first ij = ij
    ... | second no with asymmetric i j ji (c _ _ (decEq i) (probe i j no))
    ...   | ()

    transitive : ∀ i j k → E i j → E j k → E i k
    transitive i j k ij jk with edge i k
    ... | first ik = ik
    ... | second no with gap i j k (symmetry k j jk) (symmetry j i ij)
      (c _ _ (decEq i) (probe i k no))
    ...   | ()
