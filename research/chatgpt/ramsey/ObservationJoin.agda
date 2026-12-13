{-# OPTIONS --cubical --safe #-}
module ObservationJoin where
open import ContactDuality using (Both; both; Pick; pick; Not; Choice; first; second)

-- An assignment consists of a shared part and two private parts.
-- Local violations read one side only. A mixed violation can read both.
module Join (I A B : Set) (badA : I → A → Set) (badB : I → B → Set)
            (mixed : I → A → B → Set) where
  data Violation (i : I) (a : A) (b : B) : Set where
    fromA : badA i a → Violation i a b
    fromB : badB i b → Violation i a b
    across : mixed i a b → Violation i a b

  PairAt : I → A → B → Set
  PairAt i a b = Both (Not (badA i a)) (Not (badB i b))
  Compatible : I → A → B → Set
  Compatible i a b = Both (PairAt i a b) (Not (mixed i a b))

  split : ∀ i a b → Not (Violation i a b) → Compatible i a b
  split i a b ok = both (both (λ p → ok (fromA p)) (λ p → ok (fromB p)))
                        (λ p → ok (across p))
  glue : ∀ i a b → Compatible i a b → Not (Violation i a b)
  glue i a b (both (both f _) _) (fromA p) = f p
  glue i a b (both (both _ g) _) (fromB p) = g p
  glue i a b (both _ h) (across p) = h p

  Common = Pick I (λ i → Both (Pick A (λ a → Not (badA i a)))
                               (Pick B (λ b → Not (badB i b))))
  Global = Pick I (λ i → Pick A (λ a → Pick B (λ b → Not (Violation i a b))))
  BlockAll = ∀ i a b → PairAt i a b → mixed i a b

  project : Global → Common
  project (pick i (pick a (pick b ok))) with split i a b ok
  ... | both (both f g) _ = pick i (both (pick a f) (pick b g))
  independent : (∀ i a b → PairAt i a b → Not (mixed i a b)) → Common → Global
  independent clear (pick i (both (pick a f) (pick b g))) =
    pick i (pick a (pick b (glue i a b (both (both f g) (clear i a b (both f g))))))

  blocked : BlockAll → Not Global
  blocked allBad (pick i (pick a (pick b ok))) with split i a b ok
  ... | both local clear = clear (allBad i a b local)
  complete : (∀ i a b → Choice (mixed i a b) (Not (mixed i a b))) →
             Not Global → BlockAll
  complete decide none i a b local with decide i a b
  ... | first p = p
  ... | second clear with none (pick i (pick a (pick b (glue i a b (both local clear)))) )
  ...   | ()

  Failure = Choice (Not Common) (Both Common BlockAll)
  classify : Choice Common (Not Common) →
             (∀ i a b → Choice (mixed i a b) (Not (mixed i a b))) →
             Not Global → Failure
  classify (first p) decide none = second (both p (complete decide none))
  classify (second f) decide none = first f
  reject : Failure → Not Global
  reject (first f) ok = f (project ok)
  reject (second (both _ allBad)) ok = blocked allBad ok

  -- Private data can be replaced if the mixed test is unchanged.
  substituteA : ∀ i a a' → Not (badA i a') →
    (∀ b → Not (badB i b) → mixed i a' b → mixed i a b) →
    ∀ b → Not (Violation i a b) → Not (Violation i a' b)
  substituteA i a a' good transfer' b ok with split i a b ok
  ... | both (both _ g) clear = glue i a' b (both (both good g)
      (λ p → clear (transfer' b g p)))
