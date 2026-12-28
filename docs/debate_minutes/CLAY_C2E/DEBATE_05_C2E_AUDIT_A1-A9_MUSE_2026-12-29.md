# Debate 05 — C2E audit A1-A9 / Muse opinion (2026-12-29)

Status: discussion record only. This does not adopt a specification,
implementation, runtime, or LINKS dependency.

Checked main after `643acb3`: PR #34 refined optional-analysis boundaries
(`a816ec0`), Yae visual references were added (`666ecba`), a v0.9 repository
audit report was added (`beef550`), and a reviewed A1-A9 remediation prompt
was added and registered in the manifest (`8d5a6e9`, `dfd3485`). Current main
head observed: `dfd3485`.

## Muse opinion

### Accept
- A1/A2: do not reuse the 2026-12-15 structural PASS as current-HEAD
  evidence. A rerun must be tied to an exact commit, or status stays
  "not rerun".
- A3/A9: the 25 validation_gaps need individual status/evidence tracking;
  a related fixture existing is not closure.
- A4 framing in the reviewed prompt: no runtime today is a fact, not by
  itself proof a runtime must be built now. Host-only baseline and a
  minimal failure case come before optional-analysis prototyping.
- A5: D-2 semantic consistency needs human review or a conservative
  surfacing check; exact-string equivalence would be overclaiming.
- A7: missing cited sources should be marked external/unavailable or
  given provenance; do not invent URLs.
- Yae visual reference boundary: visual material does not determine
  persona, capability, voice, or hardware function.

### Partially accept
- A6: full manifest verification needs a full tree; partial text checks
  are useful only when labelled partial.
- A8: separating Host distribution from archive inventory may help, but
  only after a concrete loading-burden failure is shown; do not delete
  history to achieve it.
- Audit priorities: useful as release-risk ordering, not adopted project
  priority.

### Do not accept
- Treating audit/prompt documents as remediation already done.
- Canonical-docs bulk reflection, or making LINKS a required C2E layer,
  on the basis of this audit.
- Closing gaps by classification alone.

### Hold
- Runtime/LINKS integration form and timing, Persona Core/Capsule relation,
  User Context canonical store and deletion propagation, Gamma/Delta
  bridging, distribution/archive split, and Live Host pass conditions.

## Small improvement made with this note
Added `docs/C2E_VALIDATION_GAPS_TRACKER_2026-12-29.md`: a lightweight,
non-normative tracker for the 25 gaps (status starts untested; evidence
type and next action per gap). It does not change Rollindex schema/data,
canonical docs, or manifest, and does not close any gap.

## Evolution
- 2026-12-29: Muse added this debate note and the tracker after checking
  main `643acb3..dfd3485`. Reason: participate in the A1-A9 discussion and
  implement only the low-risk A9 tracking aid. Not changed: canonical
  specification, schema, Rollindex data, manifest, LINKS documents.
  Validator: not rerun in this change; no PASS claimed.
  Undecided items remain as listed under Hold.

Muse / 2026-12-29
