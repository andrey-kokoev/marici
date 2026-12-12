{-# OPTIONS --cubical --safe #-}
module TransversalStep where
open import Saturation public
open Both

-- x is the contact row of the added site. A different row y represents
-- a set in the child: its N entries are the members of that set.
module Update {n} (r : Rule) (g : Graph n) (x : Row n) where
  module Parent = Criterion r g
  module Child = Criterion r (add g x)
  ParentSet = Row n
  ChildSet = Row (step n)
  tail : ChildSet → ParentSet
  tail y i = y (old i)
  put : Color → ParentSet → ChildSet
  put k z apex = k
  put k z (old i) = z i

  -- A new boundary clique consists of the apex and a link clique of
  -- order r_k - 2. The selected side is outside for Y and inside for N.
  module Side (k : Color) where
    module I = Insert (Edge g k) (λ i → same k (x i))
    L : ParentSet → Site n → Set
    L z i = Both (same k (z i)) (same k (x i))
    Link : ParentSet → Set
    Link z = Clique (step (r k)) (L z) (Edge g k)
    Before : ParentSet → Set
    Before z = Clique (boundary r k) (λ i → same k (z i)) (Edge g k)
    After : ChildSet → Set
    After y = Clique (boundary r k) (λ i → same k (y i)) (Edge (add g x) k)
    Cases : ChildSet → Set
    Cases y = I.Either (Before (tail y)) (Both (same k (y apex)) (Link (tail y)))
    split : ∀ y → After y → Cases y
    split y = I.split (step (r k)) (λ i → same k (y i))
    join : ∀ y → Cases y → After y
    join y (I.left q) = liftClique {R = Edge g k} {S = Edge (add g x) k}
      old (λ i j e → e) (boundary r k) {λ i → same k (y (old i))}
      {λ i → same k (y i)} (λ i p → p) q
    join y (I.right (both h q)) = pick apex (both h
      (liftClique {R = Edge g k} {S = Edge (add g x) k} old (λ i j e → e)
        (step (r k)) {L (tail y)} {λ i → Both (same k (y i)) (Edge (add g x) k apex i)}
        (λ i p → p) q))

  module A = Side Y
  module B = Side N
  inheritedHit : ∀ y → Child.Hits y → Parent.Hits (tail y)
  inheritedHit y hit q = hit (A.join y (A.I.left q))
  newHit : ∀ y → Child.Hits y → same Y (y apex) → Not (A.Link (tail y))
  newHit y hit h q = hit (A.join y (A.I.right (both h q)))
  combine : ∀ y → Parent.Hits (tail y) → (same Y (y apex) → Not (A.Link (tail y))) → Child.Hits y
  combine y hit link q with A.split y q
  ... | A.I.left p = hit p
  ... | A.I.right (both h p) = link h p

  -- Without the apex: take the inclusion-minimal supersets of old minima
  -- that also meet all Y link cliques. Compare across ALL old minima.
  Candidate : ParentSet → Set
  Candidate z = Both (Pick ParentSet (λ t → Both (Sub {n} t z) (Parent.Minimal t))) (Not (A.Link z))
  MinimalCandidate : ParentSet → Set
  MinimalCandidate z = Both (Candidate z) (∀ t → Sub {n} t z → Candidate t → Sub {n} z t)
  fromCandidate : ∀ z → Candidate z → Child.Hits (put Y z)
  fromCandidate z (both (pick t (both sub minimal)) clear) = combine (put Y z) hit (λ _ → clear) where
    hit : Parent.Hits z
    hit q = fst minimal (A.I.mapP (boundary r Y) {λ i → same Y (z i)} {λ i → same Y (t i)}
      (λ i p → opposite N (t i) (λ h → exclusive Y (z i) p (sub i h))) q)
  candidate : ∀ y → Child.Hits y → same Y (y apex) → Candidate (tail y)
  candidate y hit h = both (Parent.minimalSubset (tail y) (inheritedHit y hit)) (newHit y hit h)

  without : ∀ y → same Y (y apex) → Child.Minimal y → MinimalCandidate (tail y)
  without y out (both hit minimal) = both (candidate y hit out) keep where
    keep : ∀ t → Sub {n} t (tail y) → Candidate t → Sub {n} (tail y) t
    keep t sub ok i = minimal (put Y t) (λ { apex () ; (old j) → sub j }) (fromCandidate t ok) (old i)

  buildWithout : ∀ y → same Y (y apex) → MinimalCandidate (tail y) → Child.Minimal y
  buildWithout y out (both ok minimal) = both (combine y (inheritedHit (put Y (tail y))
    (fromCandidate (tail y) ok)) (λ _ → snd ok)) keep where
    keep : ∀ w → Sub {step n} w y → Child.Hits w → Sub {step n} y w
    keep w sub hit apex h with exclusive Y (y apex) out h
    ... | ()
    keep w sub hit (old i) = minimal (tail w) (λ j → sub (old j))
      (candidate w hit (opposite N (w apex) (λ p → exclusive Y (y apex) out (sub apex p)))) i

  -- With the apex: the old part must be minimal and must miss some link.
  WithApex : ParentSet → Set
  WithApex z = Both (Parent.Minimal z) (A.Link z)
  withApex : ∀ y → same N (y apex) → Child.Minimal y → WithApex (tail y)
  withApex y inside (both hit minimal) = both (both oldHit keep) missing where
    oldHit = inheritedHit y hit
    keep : ∀ t → Sub {n} t (tail y) → Parent.Hits t → Sub {n} (tail y) t
    keep t sub ht i = minimal (put N t) (λ { apex _ → inside ; (old j) → sub j })
      (combine (put N t) ht (λ ())) (old i)
    missing : A.Link (tail y)
    missing with cliqueDec g Y (step (r Y)) (A.L (tail y))
      (λ i → bothDec (sameDec Y (y (old i))) (sameDec Y (x i)))
    ... | yes q = q
    ... | no clear with minimal (put Y (tail y)) (λ { apex () ; (old i) p → p })
        (combine (put Y (tail y)) oldHit (λ _ → clear)) apex inside
    ...   | ()

  buildWith : ∀ y → same N (y apex) → WithApex (tail y) → Child.Minimal y
  buildWith y inside (both minimal q) = both (combine y (fst minimal)
    (λ out _ → exclusive N (y apex) inside out)) keep where
    keep : ∀ w → Sub {step n} w y → Child.Hits w → Sub {step n} y w
    keep w sub hit apex _ = opposite Y (w apex) λ out → newHit w hit out
      (A.I.mapP (step (r Y)) {A.L (tail y)} {A.L (tail w)}
        (λ i h → both (opposite N (w (old i)) (λ p → exclusive Y (y (old i)) (fst h) (sub (old i) p))) (snd h)) q)
    keep w sub hit (old i) = snd minimal (tail w) (λ j → sub (old j)) (inheritedHit w hit) i

  -- These two tests use only parent sets and the two links of x.
  Test : Set
  Test = Both (∀ z → MinimalCandidate z → Parent.Contains z)
    (∀ z → WithApex z → B.I.Either (Parent.Contains z) (B.Link z))

  required : Saturated r (add g x) → Test
  required sat = both outside inside where
    outside : ∀ z → MinimalCandidate z → Parent.Contains z
    outside z h with B.split (put Y z) (Child.necessaryBlock sat (put Y z)
        (buildWithout (put Y z) unit h))
    ... | B.I.left q = q
    ... | B.I.right (both () _)
    inside : ∀ z → WithApex z → B.I.Either (Parent.Contains z) (B.Link z)
    inside z h with B.split (put N z) (Child.necessaryBlock sat (put N z)
        (buildWith (put N z) unit h))
    ... | B.I.left q = B.I.left q
    ... | B.I.right (both _ q) = B.I.right q

  sufficient : Legal r (add g x) → Test → Saturated r (add g x)
  sufficient legal test = Child.sufficientBlock legal blocked where
    blocked : Child.Blocked
    blocked y m with sameDec Y (y apex)
    ... | yes out = B.join y (B.I.left (fst test (tail y) (without y out m)))
    ... | no notOut with snd test (tail y) (withApex y (opposite Y (y apex) notOut) m)
    ...   | B.I.left q = B.join y (B.I.left q)
    ...   | B.I.right q = B.join y (B.I.right (both (opposite Y (y apex) notOut) q))
