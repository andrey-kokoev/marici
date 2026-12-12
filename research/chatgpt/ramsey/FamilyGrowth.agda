{-# OPTIONS --cubical --safe #-}
module FamilyGrowth where
open import ContactDuality
open Both

-- N selects a site. This bit is independent of the clique color.
module Slice (n : Shape) where
  put : Color → Row n → Row (step n)
  put k z apex = k
  put k z (old i) = z i
  at : Color → Sets.FamilyOf (step n) → Sets.FamilyOf n
  at k F z = F (put k z)

  -- Duality exchanges the two slices. Only extensionality under subset
  -- inclusion is needed, not equality of functions.
  switch : ∀ k F → Sets.Up (step n) F → ∀ z → Both
    (at k (Sets.Dual (step n) F) z → Sets.Dual n (at (opp k) F) z)
    (Sets.Dual n (at (opp k) F) z → at k (Sets.Dual (step n) F) z)
  switch k F upF z = both (λ deny q → deny (upF v w vw q)) (λ deny q → deny (upF w v wv q)) where
    v = put (opp k) (Sets.complement n z)
    w = Sets.complement (step n) (put k z)
    vw : Sub {step n} v w
    vw apex p = p
    vw (old i) p = p
    wv : Sub {step n} w v
    wv apex p = p
    wv (old i) p = p

-- The entire tower of positive orders is closed under addition. For
-- order one, the predecessor is the constantly true order-zero layer.
Layer : ∀ {n} → Graph n → Color → Shape → Sets.FamilyOf n
Layer {n} g c s z = Clique s (In {n} z) (Edge g c)
mono : ∀ {n} (g : Graph n) c s → Sets.Up n (Layer g c s)
mono {n} g c s z w sub = Insert.mapP (Edge g c) All s {In {n} z} {In {n} w} sub

module Grow {n} (g : Graph n) (x : Row n) (c : Color) (s : Shape) where
  open Slice n
  module I = Insert (Edge g c) (λ i → same c (x i))
  F = Layer g c (step s)
  L = Layer g c s
  H = Layer (add g x) c (step s)
  -- Restrict the lower layer to the c-neighbors of the new site.
  mask : Row n → Row n
  mask z i with sameDec c (x i)
  ... | yes _ = z i
  ... | no _ = Y
  unpack : ∀ z i → In {n} (mask z) i → Both (In {n} z i) (same c (x i))
  unpack z i a with sameDec c (x i)
  ... | yes e = both a e
  ... | no _ with a
  ...   | ()
  pack : ∀ z i → Both (In {n} z i) (same c (x i)) → In {n} (mask z) i
  pack z i (both a e) with sameDec c (x i)
  ... | yes _ = a
  ... | no deny with deny e
  ...   | ()
  Link : Sets.FamilyOf n
  Link z = L (mask z)
  tail : Row (step n) → Row n
  tail y i = y (old i)
  Formula : Sets.FamilyOf (step n)
  Formula y = Choice (F (tail y)) (Both (In {step n} y apex) (Link (tail y)))
  split : ∀ y → H y → Formula y
  split y q with I.split s (In {step n} y) q
  ... | I.left p = first p
  ... | I.right (both a p) = second (both a (I.mapP s
    {λ i → Both (In {n} (tail y) i) (same c (x i))} {In {n} (mask (tail y))} (pack (tail y)) p))
  join : ∀ y → Formula y → H y
  join y (first q) = liftClique {R = Edge g c} {S = Edge (add g x) c} old (λ i j e → e)
    (step s) {In {n} (tail y)} {In {step n} y} (λ i p → p) q
  join y (second (both a q)) = pick apex (both a
    (liftClique {R = Edge g c} {S = Edge (add g x) c} old (λ i j e → e) s
      {In {n} (mask (tail y))} {λ i → Both (In {step n} y i) (Edge (add g x) c apex i)}
      (unpack (tail y)) q))

  -- Ordinary removal: omit apex from the selection.
  remove : ∀ z → at Y H z → F z
  remove z q with split (put Y z) q
  ... | first p = p
  ... | second (both () _)
  restore : ∀ z → F z → at Y H z
  restore z q = join (put Y z) (first q)

  -- Dual growth: an old hitting set must also hit the link unless
  -- the new site itself is selected.
  DualFormula : Sets.FamilyOf (step n)
  DualFormula y = Both (Sets.Dual n F (tail y))
    (In {step n} (Sets.complement (step n) y) apex → Sets.Dual n Link (tail y))
  dualSplit : ∀ y → Sets.Dual (step n) H y → DualFormula y
  dualSplit y deny = both (λ q → deny (join _ (first q)))
    (λ a q → deny (join _ (second (both a q))))
  dualJoin : ∀ y → DualFormula y → Sets.Dual (step n) H y
  dualJoin y (both f l) q with split (Sets.complement (step n) y) q
  ... | first p = f p
  ... | second (both a p) = l a p
  dualRemove : ∀ z → at N (Sets.Dual (step n) H) z → Sets.Dual n F z
  dualRemove z q = fst (dualSplit (put N z) q)
  dualRestore : ∀ z → Sets.Dual n F z → at N (Sets.Dual (step n) H) z
  dualRestore z q = dualJoin (put N z) (both q (λ ()))
  dualOutside : ∀ z → at Y (Sets.Dual (step n) H) z → Both (Sets.Dual n F z) (Sets.Dual n Link z)
  dualOutside z q with dualSplit (put Y z) q
  ... | both f l = both f (l unit)
  dualOutsideBack : ∀ z → Both (Sets.Dual n F z) (Sets.Dual n Link z) → at Y (Sets.Dual (step n) H) z
  dualOutsideBack z (both f l) = dualJoin (put Y z) (both f (λ _ → l))

-- Recover the row using only the child pair family of one color.
singleton : ∀ n → Site n → Row n
singleton n i j with equalSite n i j
... | yes _ = N
... | no _ = Y
selected : ∀ n i → In {n} (singleton n i) i
selected n i with equalSite n i i
... | yes _ = unit
... | no deny with deny refl
...   | ()
unique : ∀ n i j → In {n} (singleton n i) j → i ≡ j
unique n i j h with equalSite n i j
... | yes e = e
... | no _ with h
...   | ()

module RowTest {n} (g : Graph n) (x : Row n) (c : Color) (i : Site n) where
  open Slice n
  module G = Grow g x c (step end)
  z = singleton n i
  Test = G.H (put N z)
  readRow : Test → same c (x i)
  readRow q with G.split (put N z) q
  ... | first (pick j (both a (pick k (both (both b e) _)))) with unique n i j a | unique n i k b
  ...   | refl | refl with loopless g c i e
  ...     | ()
  readRow q | second (both _ (pick j (both a _))) with G.unpack z j a
  ... | both b e with unique n i j b
  ...   | refl = e
  writeRow : same c (x i) → Test
  writeRow e = G.join (put N z) (second (both unit (pick i (both (G.pack z i (both (selected n i) e)) unit))))
