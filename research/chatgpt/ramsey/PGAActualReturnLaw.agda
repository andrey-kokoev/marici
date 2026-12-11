{-# OPTIONS --safe --cubical #-}
module PGAActualReturnLaw where

open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import PGAAbstractJourney
import PGAActualPeakLaw as A
import PGAFrameReturnLaw as R

module Generic (π : Plane) (p q : Plane.Point π) (h : Bool)
  (rest : Plane.Point π → Plane.Point π → List (Plane.Point π))
  (pent top : Plane.Point π → Plane.Point π → List (Plane.Point π) → Walk.Rel π → Walk.Rel π) where
  module L = R.Generic π p q h rest pent top
  module Path = A.Steps π p q rest pent top
  module Journey (laws : L.Local) where
    open L.Local laws
    open Path.Tests self distinct ms ss mp sp rp pp public
    open L.Proof.FromPeak laws Path.finalRel actual public using (return1; double; restores)

-- No caller-selected tail or relations at this interface.
module Frame (π : Plane) (p q : Plane.Point π) (h : Bool) = Generic π p q h (Walk.polygonRest π h) (Walk.polygonRelation π) (Walk.reflectedRelation π)
