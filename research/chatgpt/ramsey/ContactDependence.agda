{-# OPTIONS --cubical --safe #-}
module ContactDependence where
open import Restriction public
open Both
open Pick

data Dec (A : Set) : Set where
  yes : A → Dec A
  no : Not A → Dec A

-- Constructive search on the finite positions already used by Contact.
search : ∀ n (P : Site n → Set) → (∀ v → Dec (P v)) → Dec (Pick (Site n) P)
search end P test = no λ { (pick () _) }
search (step n) P test with test apex
... | yes p = yes (pick apex p)
... | no notHere with search n (λ i → P (old i)) (λ i → test (old i))
...   | yes (pick i p) = yes (pick (old i) p)
...   | no none = no λ { (pick apex p) → notHere p ; (pick (old i) p) → none (pick i p) }

equalSite : ∀ n (i j : Site n) → Dec (i ≡ j)
equalSite end ()
equalSite (step n) apex apex = yes refl
equalSite (step n) apex (old j) = no λ ()
equalSite (step n) (old i) apex = no λ ()
equalSite (step n) (old i) (old j) with equalSite n i j
... | yes e = yes (cong old e)
... | no ne = no λ e → ne (oldSite i j e)

opposite : ∀ c t → Not (same c t) → same (opp c) t
opposite Y Y f = f unit
opposite Y N _ = unit
opposite N Y _ = unit
opposite N N f = f unit
exclusive : ∀ c t → same c t → same (opp c) t → Void
exclusive Y Y _ ()
exclusive Y N ()
exclusive N Y ()
exclusive N N _ ()

-- Fix one restriction Q of color c. P lists all other restrictions of
-- that color. D lists the restrictions of the opposite color. All rows
-- are allowed before these restrictions are imposed. Groups need not have
-- equal sizes. For a graph, use its boundary cliques, each listed once.
module Test {n m : Shape} {K : Set} (c : Color) (Q : Site n → Set)
  (P : Site m → Site n → Set) (D : K → Site n → Set)
  (member : ∀ j v → Dec (P j v)) where

  data Index : Set where
    focus : Index
    peer : Site m → Index
    rival : K → Index

  Bad : Index → Row n → Set
  Bad focus x = ∀ v → Q v → same c (x v)
  Bad (peer j) x = ∀ v → P j v → same c (x v)
  Bad (rival k) x = ∀ v → D k v → same (opp c) (x v)
  open Family {n} All Bad public

  Selection = Site m → Site n
  Used : Selection → Site n → Set
  Used f v = Pick (Site m) (λ j → f j ≡ v)

  record Valid (f : Selection) : Set where
    field inside : ∀ j → P j (f j)
          outside : ∀ j → Not (Q (f j))
          avoids : ∀ k → Not (∀ v → D k v → Used f v)
  open Valid
  Certificate = Pick Selection Valid

  -- Extract one opposite contact per peer. A selected site can serve
  -- several peers. No selected site can belong to the focus.
  extract : Independent focus → Certificate
  extract (pick x (both (both _ only) hit)) = pick f record
    { inside = λ j → fst (rest (choose j))
    ; outside = λ j q → exclusive c (x (f j)) (hit (f j) q) (off j)
    ; avoids = λ k cover → notRival k (only (rival k) (λ v d → usedOff v (cover v d))) }
    where
    notPeer : ∀ j → peer j ≡ focus → Void
    notPeer j ()
    notRival : ∀ k → rival k ≡ focus → Void
    notRival k ()
    Candidate : Site m → Site n → Set
    Candidate j v = Both (P j v) (same (opp c) (x v))
    same? : ∀ s t → Dec (same s t)
    same? Y Y = yes unit
    same? Y N = no λ ()
    same? N Y = no λ ()
    same? N N = yes unit
    test : ∀ j v → Dec (Candidate j v)
    test j v with member j v | same? (opp c) (x v)
    ... | yes p | yes h = yes (both p h)
    ... | no f | _ = no λ z → f (fst z)
    ... | _ | no f = no λ z → f (snd z)
    forced : ∀ j → Not (Pick (Site n) (Candidate j)) → Bad (peer j) x
    forced j none v p with same? c (x v)
    ... | yes h = h
    ... | no nh with none (pick v (both p (opposite c (x v) nh)))
    ...   | ()
    choose : ∀ j → Pick (Site n) (Candidate j)
    choose j with search n (Candidate j) (test j)
    ... | yes w = w
    ... | no none with notPeer j (only (peer j) (forced j none))
    ...   | ()
    f : Selection
    f j = vertex (choose j)
    off : ∀ j → same (opp c) (x (f j))
    off j = snd (rest (choose j))
    usedOff : ∀ v → Used f v → same (opp c) (x v)
    usedOff _ (pick j refl) = off j

  -- Put the opposite color exactly on the selected sites. This may differ
  -- from the row used to extract f. This is not a reversible graph move.
  construct : Certificate → Independent focus
  construct (pick f valid) = pick x (both (both unit only) hit) where
    used? : ∀ v → Dec (Used f v)
    used? v = search m (λ j → f j ≡ v) (λ j → equalSite n (f j) v)
    x : Row n
    x v with used? v
    ... | yes _ = opp c
    ... | no _ = c
    self : ∀ t → same t t
    self Y = unit
    self N = unit
    disjoint : ∀ v → Used f v → Not (Q v)
    disjoint _ (pick j refl) = outside valid j
    hit : Bad focus x
    hit v q with used? v
    ... | no _ = self c
    ... | yes u with disjoint v u q
    ...   | ()
    selected : ∀ v → Used f v → Not (same c (x v))
    selected v u with used? v
    ... | yes _ = λ h → exclusive c (opp c) h (self (opp c))
    ... | no none = λ _ → none u
    covered : ∀ v → same (opp c) (x v) → Used f v
    covered v h with used? v
    ... | yes u = u
    ... | no _ with exclusive c c (self c) h
    ...   | ()
    only : ∀ i → Bad i x → i ≡ focus
    only focus _ = refl
    only (peer j) bad with selected (f j) (pick j refl) (bad (f j) (inside valid j))
    ... | ()
    only (rival k) bad with avoids valid k (λ v d → covered v (bad v d))
    ... | ()

  dependence : Redundant focus → Not Certificate
  dependence r cert = excludes focus r (construct cert)
  obstruction : Not Certificate → Redundant focus
  obstruction none = redundant focus (λ witness → none (extract witness))

  -- Sufficient local obstruction: every site of one rival is compulsory.
  Forced : Site n → Set
  Forced v = Pick (Site m) (λ j → ∀ w → P j w → Not (Q w) → w ≡ v)
  trapped : ∀ k → (∀ v → D k v → Forced v) → Redundant focus
  trapped k force = obstruction λ { (pick f ok) → avoids ok k (cover f ok) } where
    cover : ∀ f → Valid f → ∀ v → D k v → Used f v
    cover f ok v d with force v d
    ... | pick j unique = pick j (unique (f j) (inside ok j) (outside ok j))
