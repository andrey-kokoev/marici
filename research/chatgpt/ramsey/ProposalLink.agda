{-# OPTIONS --cubical --safe #-}
module ProposalLink where
open import ContactDuality hiding (Survives)
open import FamilyGrowth using (module Slice; module Grow)
open Both

-- g contains the fixed sites AND all remaining proposals. It need not be
-- legal on the whole set. The selector pins fixed sites and varies proposals.
module Proposal {n m} (r : Rule) (g : Graph n) (x : Row n)
  (select : Row m → Row n) where
  open Slice m
  module C (c : Color) = Grow g x c (boundary r c)
  open Sets m

  Before Delta After : FamilyOf
  Before z = Violation r g done (select z)
  Delta z = Pick Color (λ c → C.Link c (select z))
  After z = Violation r (add g x) done (Slice.put n N (select z))

  -- On the proposal coordinates only, apex denotes the decision to use x.
  Bad : Sets.FamilyOf (step m)
  Bad y = Violation r (add g x) done
    (Slice.put n (y apex) (select (λ i → y (old i))))

  omitX : ∀ z → Both (at Y Bad z → Before z) (Before z → at Y Bad z)
  omitX z = both (λ { (pick c q) → pick c (C.remove c (select z) q) })
                 (λ { (pick c q) → pick c (C.restore c (select z) q) })

  split : ∀ z → After z → Choice (Before z) (Delta z)
  split z (pick c q) with C.split c (Slice.put n N (select z)) q
  ... | first p = first (pick c p)
  ... | second (both _ p) = second (pick c p)

  keep : ∀ z → Before z → After z
  keep z (pick c p) = pick c (C.join c (Slice.put n N (select z)) (first p))
  create : ∀ z → Delta z → After z
  create z (pick c p) = pick c (C.join c (Slice.put n N (select z)) (second (both unit p)))

  legal : ∀ z → Both (Not (After z) → Both (Not (Before z)) (Not (Delta z)))
                      (Both (Not (Before z)) (Not (Delta z)) → Not (After z))
  legal z = both (λ h → both (λ p → h (keep z p)) (λ p → h (create z p))) back' where
    back' : Both (Not (Before z)) (Not (Delta z)) → Not (After z)
    back' h p with split z p
    ... | first q = fst h q
    ... | second q = snd h q

  hit : ∀ z → Both (Dual After z → Both (Dual Before z) (Dual Delta z))
                    (Both (Dual Before z) (Dual Delta z) → Dual After z)
  hit z = legal (complement z)

  Minimal : FamilyOf → FamilyOf
  Minimal F z = Both (F z) (∀ w → Sub {m} w z → F w → Sub {m} z w)

  -- A new minimal conflict is a minimal delta on a previously legal set.
  born : ∀ z → Both (Minimal After z) (Not (Before z)) → Minimal Delta z
  born z (both (both p least) ok) with split z p
  ... | first q with ok q
  ...   | ()
  born z (both (both p least) ok) | second q = both q (λ w sub d → least w sub (create w d))

  module Ordered (mono : ∀ z w → Sub {m} z w → Sub {n} (select z) (select w)) where
    upBefore : Up Before
    upBefore z w sub = upV r g done _ _ (mono z w sub)
    upBad : Sets.Up (step m) Bad
    upBad z w sub = upV r (add g x) done _ _
      (λ { apex p → sub apex p ; (old i) p → mono (λ j → z (old j)) (λ j → w (old j))
        (λ j → sub (old j)) i p })

    dualLink : ∀ z → Both (at Y (Sets.Dual (step m) Bad) z → Dual After z)
                          (Dual After z → at Y (Sets.Dual (step m) Bad) z)
    dualLink = switch Y Bad upBad

    birth : ∀ z → Both (Minimal Delta z) (Not (Before z)) → Minimal After z
    birth z (both (both d least) ok) = both (create z d) check where
      check : ∀ w → Sub {m} w z → After w → Sub {m} z w
      check w sub p with split w p
      ... | first q with ok (upBefore w z sub q)
      ...   | ()
      check w sub p | second q = least w sub q

    -- No proper subset can carry a new restriction. Equality is allowed.
    Survives : FamilyOf
    Survives z = Both (Minimal Before z) (∀ w → Sub {m} w z → Delta w → Sub {m} z w)
    survive : ∀ z → Survives z → Minimal After z
    survive z (both (both p least) shield) = both (keep z p) check where
      check : ∀ w → Sub {m} w z → After w → Sub {m} z w
      check w sub a with split w a
      ... | first q = least w sub q
      ... | second q = shield w sub q
    classify : ∀ z → Minimal After z → Choice (Survives z) (Both (Minimal Delta z) (Not (Before z)))
    classify z a with decV r g done (select z)
    ... | yes p = first (both (both p (λ w s q → snd a w s (keep w q)))
                              (λ w s d → snd a w s (create w d)))
    ... | no ok = second (both (born z (both a ok)) ok)
