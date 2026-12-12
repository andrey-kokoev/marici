{-# OPTIONS --cubical --safe #-}
module Delta where
open import FamilyGrowth
open import ContactDuality
open Both

-- Select exactly two old sites. No old triangle fits in this set.
pairSet : ∀ n → Site n → Site n → Row n
pairSet n i j k with equalSite n i k
... | yes _ = N
... | no _ = singleton n j k
leftIn : ∀ n i j → In {n} (pairSet n i j) i
leftIn n i j with equalSite n i i
... | yes _ = unit
... | no deny with deny refl
...   | ()
rightIn : ∀ n i j → In {n} (pairSet n i j) j
rightIn n i j with equalSite n i j
... | yes _ = unit
... | no _ = selected n j
inside : ∀ n i j k → In {n} (pairSet n i j) k → Choice (i ≡ k) (j ≡ k)
inside n i j k p with equalSite n i k
... | yes e = first e
... | no _ = second (unique n j k p)
absurd : ∀ {A : Set} → Void → A
absurd ()

module DeltaTest {n} (g : Graph n) where
  -- s counts the excess above triangle order.
  Change : Row n → Color → Shape → Row n → Set
  Change x c s z = Both (Grow.Link g x c (step (step s)) z)
    (Not (Layer g c (step (step (step s))) z))
  Tri : Row n → Color → Site n → Site n → Set
  Tri x c i j = Both (Edge g c i j) (Both (same c (x i)) (same c (x j)))
  uniquePair : ∀ c i j u v → In {n} (pairSet n i j) u → In {n} (pairSet n i j) v → Edge g c u v →
    Choice (Both (i ≡ u) (j ≡ v)) (Both (i ≡ v) (j ≡ u))
  uniquePair c i j u v a b e with inside n i j u a | inside n i j v b
  ... | first refl | first refl = absurd (loopless g c i e)
  ... | second refl | second refl = absurd (loopless g c j e)
  ... | first p | second q = first (both p q)
  ... | second p | first q = second (both q p)
  noOld : ∀ c i j → Not (Layer g c (step twoSites) (pairSet n i j))
  noOld c i j (pick u (both a (pick v (both (both b e) (pick w (both (both (both d f) h) _))))))
    with uniquePair c i j u v a b e | inside n i j w d
  ... | first (both refl refl) | first refl = loopless g c i f
  ... | first (both refl refl) | second refl = loopless g c j h
  ... | second (both refl refl) | first refl = loopless g c i h
  ... | second (both refl refl) | second refl = loopless g c j f
  showTri : ∀ x c i j → Tri x c i j → Change x c end (pairSet n i j)
  showTri x c i j (both e (both a b)) = both (pick i (both (pack i (both (leftIn n i j) a))
    (pick j (both (both (pack j (both (rightIn n i j) b)) e) unit)))) (noOld c i j) where
    pack = Grow.pack g x c twoSites (pairSet n i j)
  readTri : ∀ x c i j → Change x c end (pairSet n i j) → Tri x c i j
  readTri x c i j (both (pick u (both p (pick v (both (both q e) _)))) _)
    with Grow.unpack g x c twoSites (pairSet n i j) u p | Grow.unpack g x c twoSites (pairSet n i j) v q
  ... | both a h | both b k with uniquePair c i j u v a b e
  ...   | first (both refl refl) = both e (both h k)
  ...   | second (both refl refl) = both (symmetric g c j i e) (both k h)

  Preserves : Row n → Row n → Set
  Preserves x y = ∀ c i j → Tri x c i j → Tri y c i j
  extract : ∀ x y → (∀ c z → Change x c end z → Change y c end z) → Preserves x y
  extract x y inc c i j q = readTri y c i j (inc c _ (showTri x c i j q))
  propagate : ∀ x y → Preserves x y → ∀ c s z → Change x c s z → Change y c s z
  propagate x y inc c s z (both (pick i (both a tailQ)) clear) = both (pick i (both newHead newTail)) clear where
    module A = Grow g x c (step (step s))
    module B = Grow g y c (step (step s))
    R = Edge g c
    P = In {n} (A.mask z)
    Q = In {n} (B.mask z)
    stepPair : ∀ j → Both (P j) (R i j) → Both (Q i) (Both (Q j) (R i j))
    stepPair j (both p e) with A.unpack z i a | A.unpack z j p
    ... | both u h | both v k with inc c i j (both e (both h k))
    ...   | both _ (both l m) = both (B.pack z i (both u l)) (both (B.pack z j (both v m)) e)
    newHead = fst (stepPair (Pick.vertex tailQ) (fst (Pick.rest tailQ)))
    newTail = Insert.mapP R All (step s) {λ j → Both (P j) (R i j)} {λ j → Both (Q j) (R i j)}
      (λ j t → snd (stepPair j t)) tailQ

  -- No two contacts can change in the same direction.
  Changed : Row n → Row n → Color → Site n → Set
  Changed x y c i = Both (same c (x i)) (Not (same c (y i)))
  oneWay : ∀ x y → Preserves x y → Preserves y x → ∀ c i j → Changed x y c i → Changed x y c j → i ≡ j
  oneWay x y f b c i j (both a u) (both d v) with equalSite n i j
  ... | yes eq = eq
  ... | no ne with edgeDec g c i j
  ...   | yes e = absurd (u (fst (snd (f c i j (both e (both a d))))))
  ...   | no deny = absurd (exclusive c (x i) a (fst (snd (b (opp c) i j
      (both (other g c i j ne deny) (both (opposite c (y i) u) (opposite c (y j) v))))))) where
    other : ∀ {m} (h : Graph m) k p q → Not (p ≡ q) → Not (Edge h k p q) → Edge h (opp k) p q
    other empty k ()
    other (add h w) k apex apex diff miss = absurd (diff refl)
    other (add h w) k apex (old q) diff miss = opposite k (w q) miss
    other (add h w) k (old p) apex diff miss = opposite k (w p) miss
    other (add h w) k (old p) (old q) diff miss = other h k p q (λ e → diff (cong old e)) miss

-- Matching lower example: all old contacts Y, at most one new Y.
solid : ∀ n → Graph n
solid end = empty
solid (step n) = add (solid n) (λ _ → Y)
noN : ∀ n i j → Not (Edge (solid n) N i j)
noN (step n) apex apex ()
noN (step n) apex (old j) ()
noN (step n) (old i) apex ()
noN (step n) (old i) (old j) = noN n i j

module Collision (n : Shape) where
  open DeltaTest (solid n)
  -- apex means no Y. Each other index identifies the only Y.
  option : Site (step n) → Row n
  option apex i = N
  option (old j) i with equalSite n j i
  ... | yes _ = Y
  ... | no _ = N
  here : ∀ i → same Y (option (old i) i)
  here i with equalSite n i i
  ... | yes _ = unit
  ... | no deny = absurd (deny refl)
  only : ∀ j i → same Y (option (old j) i) → j ≡ i
  only j i h with equalSite n j i
  ... | yes e = e
  ... | no _ = absurd h
  distinct : ∀ a b → (∀ i → option a i ≡ option b i) → a ≡ b
  distinct apex apex eq = refl
  distinct apex (old j) eq = absurd (wrong (option (old j) j) (eq j) (here j)) where
    wrong : ∀ u → N ≡ u → same Y u → Void
    wrong .N refl ()
  distinct (old i) apex eq = absurd (wrong (option (old i) i) (eq i) (here i)) where
    wrong : ∀ u → u ≡ N → same Y u → Void
    wrong .N refl ()
  distinct (old i) (old j) eq = cong old (only i j (transfer (option (old i) j) (option (old j) j) (eq j) (here j))) where
    transfer : ∀ u v → u ≡ v → same Y v → same Y u
    transfer u .u refl h = h
  absent : ∀ a c i j → Not (Tri (option a) c i j)
  absent a N i j t = noN n i j (fst t)
  absent apex Y i j (both _ (both () _))
  absent (old k) Y i j (both e (both h l)) with only k i h | only k j l
  ... | refl | refl = loopless (solid n) Y k e
  identical : ∀ a b c s z → Change (option a) c s z → Change (option b) c s z
  identical a b = propagate (option a) (option b) (λ c i j t → absurd (absent a c i j t))
