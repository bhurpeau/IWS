import IWS

/-! G0.8-d — ventilation, par module, des théorèmes audités par `scripts/AuditAxioms.lean`
(même filtre : modules `IWS.*`, `thmInfo`, noms non internes). Lecture seule. -/
open Lean Elab Command

elab "#ventilation_iws" : command => do
  let env ← getEnv
  let mut parMod : Std.HashMap Name Nat := {}
  for (n, ci) in env.constants.toList do
    let some idx := env.getModuleIdxFor? n | continue
    let mod := env.header.moduleNames[idx.toNat]!
    unless (`IWS).isPrefixOf mod do continue
    unless ci matches .thmInfo _ do continue
    if n.isInternal then continue
    parMod := parMod.insert mod (parMod.getD mod 0 + 1)
  let l := parMod.toList.map (fun (m, k) => s!"{m} {k}")
  logInfo m!"{String.intercalate "\n" (l.toArray.qsort (· < ·)).toList}"

#ventilation_iws
