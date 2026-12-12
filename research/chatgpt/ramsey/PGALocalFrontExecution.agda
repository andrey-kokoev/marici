{-# OPTIONS --safe --cubical #-}
module PGALocalFrontExecution where

open import PGAMonotoneGridJourney using (Path; start; east; north)
import PGALocalFrontExtension as Ext
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M
module L = Ext.Law Ref.chart M.p M.q
open L using (E; N; push; pull; module W)
up down : ∀ {i j} → Path i j → W.State → W.State
up start s = s
up (east p) s = push E (up p s)
up (north p) s = push N (up p s)
down start s = s
down (east p) s = down p (pull E s)
down (north p) s = down p (pull N s)
tour : ∀ {i j} → Path i j → W.State → W.State
tour p s = down p (up p s)
