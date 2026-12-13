{-# OPTIONS --cubical --safe #-}
module PartnerUpdate where
open import ContactDuality using (Both; both; Pick; pick; Not; Choice; first; second)

-- A query is a color, grade and old neighborhood. Reads includes all
-- monochromatic fresh subblocks in the stored range. Direct handles the
-- remaining grades. External permission is independent of the private graph.
module Decode (Plan Query : Set) (Allowed Direct Pass : Plan → Set)
              (Reads : Plan → Query → Set) where
  Exposed : Query → Set
  Exposed d = Pick Plan (λ p → Both (Pass p) (Reads p d))
  Accept : Plan → Set
  Accept p = Both (Allowed p) (Both (Direct p) (∀ d → Reads p d → Exposed d))

  encode : (∀ p → Pass p → Both (Allowed p) (Direct p)) → ∀ p → Pass p → Accept p
  encode valid p yes with valid p yes
  ... | both ok safe = both ok (both safe (λ d r → pick p (both yes r)))

  -- A failure not detected directly uses a prohibited old part. Every plan
  -- that asks for the same neighborhood would contain the same violation.
  Extract : Set
  Extract = ∀ p → Allowed p → Direct p → Not (Pass p) →
    Pick Query (λ d → Both (Reads p d) (∀ q → Reads q d → Not (Pass q)))

  decode : Extract → (∀ p → Choice (Pass p) (Not (Pass p))) → ∀ p → Accept p → Pass p
  decode extract decide p (both ok (both safe lookup)) with decide p
  ... | first yes = yes
  ... | second no with extract p ok safe no
  ...   | pick d (both r reject) with lookup d r
  ...     | pick q (both yes hit) with reject q hit yes
  ...       | ()

  module Update (Block ChildQuery : Set) (prefix : Block → Plan)
                (covers : Block → ChildQuery → Set) where
    Table : (Plan → Set) → ChildQuery → Set
    Table test d = Pick Block (λ x → Both (test (prefix x)) (covers x d))

    mapTable : ∀ {f g} → (∀ p → f p → g p) → ∀ d → Table f d → Table g d
    mapTable change d (pick x (both ok hit)) = pick x (both (change _ ok) hit)

    exact : (∀ p → Pass p → Both (Allowed p) (Direct p)) → Extract →
      (∀ p → Choice (Pass p) (Not (Pass p))) → ∀ d →
      Both (Table Accept d → Table Pass d) (Table Pass d → Table Accept d)
    exact valid extract decide d = both (mapTable (decode extract decide) d)
                                         (mapTable (encode valid) d)
