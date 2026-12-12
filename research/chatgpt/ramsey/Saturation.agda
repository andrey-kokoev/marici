{-# OPTIONS --cubical --safe #-}
module Saturation where
open import ContactDependence public
open Both

-- Decide clique existence on the graph itself. No catalogue or list of
-- boundary groups is an input. Shape is the order of the clique sought.
sameDec : ∀ k t → Dec (same k t)
sameDec Y Y = yes unit
sameDec Y N = no λ ()
sameDec N Y = no λ ()
sameDec N N = yes unit

edgeDec : ∀ {n} (g : Graph n) k i j → Dec (Edge g k i j)
edgeDec empty k ()
edgeDec (add g x) k apex apex = no λ ()
edgeDec (add g x) k apex (old i) = sameDec k (x i)
edgeDec (add g x) k (old i) apex = sameDec k (x i)
edgeDec (add g x) k (old i) (old j) = edgeDec g k i j

bothDec : ∀ {A B} → Dec A → Dec B → Dec (Both A B)
bothDec (yes a) (yes b) = yes (both a b)
bothDec (no f) _ = no λ p → f (fst p)
bothDec _ (no f) = no λ p → f (snd p)

cliqueDec : ∀ {n} (g : Graph n) k s (P : Site n → Set) →
  (∀ i → Dec (P i)) → Dec (Clique s P (Edge g k))
cliqueDec g k end P test = yes unit
cliqueDec {n} g k (step s) P test = search n _ λ i → bothDec (test i)
  (cliqueDec g k s (λ j → Both (P j) (Edge g k i j))
    (λ j → bothDec (test j) (edgeDec g k i j)))

-- Represent a subset of sites by its indicator: N means in, Y means out.
In : ∀ {n} → Row n → Site n → Set
In x i = same N (x i)
Sub : ∀ {n} → Row n → Row n → Set
Sub {n} x y = ∀ (i : Site n) → same N (x i) → same N (y i)

module Criterion {n} (r : Rule) (g : Graph n) where
  -- S hits every Y boundary clique iff no such clique lies outside S.
  Hits : Row n → Set
  Hits x = Not (Clique (boundary r Y) (λ i → same Y (x i)) (Edge g Y))
  Contains : Row n → Set
  Contains x = Clique (boundary r N) (λ i → same N (x i)) (Edge g N)
  Minimal : Row n → Set
  Minimal x = Both (Hits x) (∀ y → Sub {n} y x → Hits y → Sub {n} x y)
  Blocked : Set
  Blocked = ∀ x → Minimal x → Contains x

  -- A hit set can be reduced without losing the hit property. For each
  -- processed site i, every further hit subset must retain i if it is in S.
  Tight : ∀ k → (Site k → Site n) → Row n → Set
  Tight k f x = ∀ y → Sub {n} y x → Hits y → ∀ i → In {n} x (f i) → In {n} y (f i)

  drop : Site n → Row n → Row n
  drop i x j with equalSite n i j
  ... | yes _ = Y
  ... | no _ = x j

  smaller : ∀ i x → Sub {n} (drop i x) x
  smaller i x j h with equalSite n i j
  ... | yes _ = h-elim h where
    h-elim : Void → same N (x j)
    h-elim ()
  ... | no _ = h

  gone : ∀ i x → Not (In {n} (drop i x) i)
  gone i x h with equalSite n i i
  ... | yes _ = h
  ... | no ne = ne refl

  -- If removal exposes a Y clique, every hit subset must keep this site.
  essential : ∀ i x → Clique (boundary r Y) (λ j → same Y (drop i x j)) (Edge g Y) →
    ∀ y → Sub {n} y x → Hits y → In {n} y i
  essential i x q y sub hit with sameDec N (y i)
  ... | yes inside = inside
  ... | no out with hit (Insert.mapP (Edge g Y) All (boundary r Y)
      {λ j → same Y (drop i x j)} {λ j → same Y (y j)} stays q)
    where
    stays : ∀ j → same Y (drop i x j) → same Y (y j)
    stays j h with equalSite n i j
    ... | yes refl = opposite N (y i) out
    ... | no _ = opposite N (y j) (λ p → exclusive Y (x j) h (sub j p))
  ...   | ()

  trim : ∀ k (f : Site k → Site n) x → Hits x →
    Pick (Row n) (λ z → Both (Sub {n} z x) (Both (Hits z) (Tight k f z)))
  trim end f x hit = pick x (both (λ i p → p) (both hit (λ y sub h ())))
  trim (step k) f x hit with trim k (λ i → f (old i)) x hit
  ... | pick z (both sub (both hz tight)) with cliqueDec g Y (boundary r Y)
      (λ j → same Y (drop (f apex) z j)) (λ j → sameDec Y (drop (f apex) z j))
  ...   | yes q = pick z (both sub (both hz keep)) where
    keep : Tight (step k) f z
    keep y sy hy apex _ = essential (f apex) z q y sy hy
    keep y sy hy (old i) p = tight y sy hy i p
  ...   | no safe = pick w (both (λ i p → sub i (less i p)) (both safe keep)) where
    w = drop (f apex) z
    less = smaller (f apex) z
    keep : Tight (step k) f w
    keep y sy hy apex p with gone (f apex) z p
    ... | ()
    keep y sy hy (old i) p = tight y (λ j h → less j (sy j h)) hy i (less (f (old i)) p)

  minimalSubset : ∀ x → Hits x → Pick (Row n) (λ z → Both (Sub {n} z x) (Minimal z))
  minimalSubset x h = trim n (λ i → i) x h

  -- Necessity supplies a concrete N clique, not just a double negation.
  necessaryBlock : Saturated r g → Blocked
  necessaryBlock sat x minimal with cliqueDec g N (boundary r N)
      (λ i → same N (x i)) (λ i → sameDec N (x i))
  ... | yes q = q
  ... | no clear with snd sat (pick x (admit {r = r} {g} {x} (fst sat)
      (λ { Y → fst minimal ; N → clear })))
  ...   | ()

  sufficientBlock : Legal r g → Blocked → Saturated r g
  sufficientBlock legal blocked = both legal stop where
    stop : Not (E (step end) r g)
    stop (pick x child) with minimalSubset x (necessary {r = r} {g} {x} child Y)
    ... | pick z (both sub minimal) = necessary {r = r} {g} {x} child N
      (Insert.mapP (Edge g N) All (boundary r N)
        {λ i → same N (z i)} {λ i → same N (x i)} sub (blocked z minimal))
