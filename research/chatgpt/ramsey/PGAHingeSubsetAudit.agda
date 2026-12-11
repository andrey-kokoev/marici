{-# OPTIONS --safe --cubical #-}
module PGAHingeSubsetAudit where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Nat using (Nat)
import Agda.Builtin.Unit
import PGAEndpointHingeControl as Control
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import PGABoundaryReadback as B
import PGARootProjection as R
import PGAClosedJourney as D
import PGAPartnerClosure as K
import PGALocalOrderLaw as Law
open Control using (module W)
import Agda.Builtin.Reflection as TC
open import Agda.Builtin.String using (String; primShowNat; primStringAppend)

-- Ablation only: the four switches refer to sides in directed boundary
-- order. They are experiment inputs, not a selector used by growth.
keep : Bool → M.Line → List M.Line → List M.Line
keep true l ls = l ∷ ls
keep false _ ls = ls
module Run (qr rs sa ap : Bool) where
  hs = keep qr (M.join M.q M.r) (keep rs (M.join M.r M.s) (keep sa (M.join M.s M.a) (keep ap (M.join M.a M.p) [])))
  module Source = R.RootHinges M.same M.join M.mirror I.sameLength B.parallel R.strip M.p M.q M.rest I.S.source hs
  xs = W.unique (W.images I.seedSites hs)
  raw = D.encode xs Source.relation
  vs = K.range (W.length xs)
  seed = K.Pass.table vs raw (Law.Pass.partner 4 vs raw (W.index M.p xs))
  table = D.Iterate.go (Law.Pass.pass 4 vs) (D.zipEq (D.zipEq I.sameE)) (W.limit (W.length xs)) seed
  result : List Nat
  result = W.length xs ∷ D.Audit.count xs raw ∷ D.Audit.count xs table ∷ []

show : List Nat → String
show [] = ""
show (x ∷ xs) = primStringAppend (primShowNat x) (primStringAppend " " (show xs))
log : String → Bool → Bool → Bool → Bool → TC.TC Agda.Builtin.Unit.⊤
log name a b c d = TC.debugPrint "hinges" 1 (TC.strErr (primStringAppend name (show (Run.result a b c d))) ∷ [])
-- Columns: sites, defined pairs before deduction, defined pairs after.
unquoteDecl = log "none: " false false false false
unquoteDecl = log "QR: " true false false false
unquoteDecl = log "RS: " false true false false
unquoteDecl = log "SA: " false false true false
unquoteDecl = log "AP: " false false false true
unquoteDecl = log "QR RS: " true true false false
unquoteDecl = log "QR SA: " true false true false
unquoteDecl = log "QR AP: " true false false true
unquoteDecl = log "RS SA: " false true true false
unquoteDecl = log "RS AP: " false true false true
unquoteDecl = log "SA AP: " false false true true
unquoteDecl = log "omit QR: " false true true true
unquoteDecl = log "omit RS: " true false true true
unquoteDecl = log "omit SA: " true true false true
unquoteDecl = log "omit AP: " true true true false
