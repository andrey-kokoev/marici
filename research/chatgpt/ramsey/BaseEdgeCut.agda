{-# OPTIONS --cubical --safe #-}
module BaseEdgeCut where

open import Agda.Builtin.Equality
open import BaseEdgePlacement using (Empty; module Over)
open import ConeBirthHistory using (Two)

module Construct (Point Line : Set) (On : Point → Line → Set)
  (meet : (l m : Line) → (l ≡ m → Empty) → Point)
  (left : ∀ l m d → On (meet l m d) l)
  (right : ∀ l m d → On (meet l m d) m)
  (unique : ∀ l m d p → On p l → On p m → p ≡ meet l m d)
  (A : Point) (base : Line) (rootOn : On A base) where

  module Cut (cut : Line) (miss : On A cut → Empty) where
    separate : base ≡ cut → Empty
    separate refl = miss rootOn

    B = meet base cut separate

    distinct : B ≡ A → Empty
    distinct eq = miss (transfer eq (right base cut separate)) where
      transfer : ∀ {p q} → p ≡ q → On p cut → On q cut
      transfer refl x = x

    placement : Two → Point
    placement = Over.place Point A (Over.end B distinct)

    -- Every admissible cut through the intended endpoint gives it back.
    readout : ∀ p → On p base → On p cut → p ≡ B
    readout = unique base cut separate

    -- In an affine chart only the base direction needs to be inspected.
    module Chart (infinity : Line) (finiteA : On A infinity → Empty) where
      different : base ≡ infinity → Empty
      different refl = finiteA rootOn

      D = meet base infinity different

      carry : ∀ {p q l} → p ≡ q → On p l → On q l
      carry refl x = x

      finiteB : (On D cut → Empty) → On B infinity → Empty
      finiteB missesDirection idealB = missesDirection
        (carry (unique base infinity different B (left base cut separate) idealB)
               (right base cut separate))

      missesDirection : (On B infinity → Empty) → On D cut → Empty
      missesDirection finite onCut = finite
        (carry (readout D (left base infinity different) onCut)
               (right base infinity different))
