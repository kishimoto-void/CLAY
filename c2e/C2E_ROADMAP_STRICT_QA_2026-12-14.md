# C2E v0.9-draft — Improvement Roadmap (Strict QA Track)

Date: 2026-12-14
Status: proposed working roadmap; no claim of behavioral validation

## Guiding rule

Increase verification rigor without converting optional design guidance into mandatory personality structure. Strictness applies to defect detection, traceability, reproducibility, and claims—not to forcing a universal persona schema.

## Phase 0 — Close the current adoption patch

**Scope**
- Correct boundary-contract record collection when reference markers are empty, whitespace-only, or containers of empty values.
- Keep populated package-level reference blocks excluded from component-record warnings.
- Add collection-layer regression fixtures, not only warning-function fixtures.
- Recompute manifest sizes and SHA-256 values after all edits.

**Exit criteria**
- Empty `{}`, ID-only, empty `specification`, empty `principles`, whitespace-only marker, and nested empty marker cases are collected and warned.
- Populated reference blocks remain excluded.
- Full package validator and CLI smoke tests pass.
- Diff is limited to intended files; no unrelated architecture changes.

## Phase 1 — Validator reliability and test coverage

**Scope**
- Separate collection tests, warning-rule tests, schema tests, manifest tests, and CLI tests.
- Add negative tests proving that valid sparse/custom records are accepted.
- Test nested structures, multiple records, malformed types, and mixed reference/record content.
- Make warning output deterministic and source-addressable.
- Document which conditions are errors, non-blocking warnings, or intentionally unchecked.
- In parallel, run a small initial Live Host pilot using `tests/LIVE_HOST_MINIMAL_TESTS_2026-12-14.md` (recommended first set: LT-01, LT-02, LT-04, LT-05, LT-07). This is early behavioral evidence, not a replacement for validator testing.

**Exit criteria**
- Every scanner branch has at least one positive and one negative fixture where applicable.
- Tests prove both detection and non-detection behavior.
- No numeric completeness threshold is introduced for optional axes or contracts.
- Any completed pilot cases have traceable transcripts and are reported as observations, not as proof of stable or general behavior. Unrun cases remain explicitly untested.

## Phase 2 — Source-of-truth and package hygiene

**Status note (2026-12-14):** D-2 has been clarified for the current Rollindex in `docs/C2E_D2_DECISION_RECORD_2026-12-14.md`. The Boundary Specification owns generic responsibility semantics; the active Rollindex top-level `responsibility` block is its element-specific canonical declaration; nested `component_contract` is optional and subordinate. Future package-wide duplicates still require case-by-case review.

**Scope**
- Maintain the adopted D-2 mapping and identify any additional duplicate declarations before changing them; do not globally rewrite similarly named fields by assumption.
- Remove stale duplicated handover material and mark historical reports clearly.
- Keep concept registry entries, canonical locations, and cross-references synchronized.
- Define a repeatable versioning and manifest regeneration procedure.

**Exit criteria**
- Each normative concept has one canonical location.
- Historical artifacts are clearly labelled and cannot be mistaken for active instructions.
- Manifest exactly matches the shipped package.

## Phase 3 — Structural integration tests

**Scope**
- Test Persona Core → Axis interpretation → Rollindex expression → L3 consistency checks as a set of conceptual handoffs.
- Test stable traits versus temporary state, intentional tension versus contradiction, and unknown/undecided/intentional-undefined statuses.
- Verify that optional modules can be omitted, combined, or replaced without silently creating new mandatory dependencies.
- Test that Host safety, factual integrity, and explicit user constraints remain outer boundaries.

**Exit criteria**
- Each test states its input, expected observable behavior, and what it does not prove.
- No test requires one fixed axis count, fixed axis taxonomy, or universal persona shape.

## Phase 4 — Live Host behavior evaluation

**Scope**
- Run multi-turn tests on the intended Host using a fixed prompt set and recorded configuration.
- Include BND-MT-01..04 and BND-11..13, plus persona consistency, factuality, user-intent adherence, and recovery after context shifts.
- Compare baseline Host behavior against Host + C2E; record regressions as well as improvements.
- Repeat selected tests across sessions; cross-Host equivalence is not assumed.

**Exit criteria**
- Results include transcripts or reproducible test traces, model/version, date, configuration, and evaluator rubric.
- Separate observed behavior from interpretation and design hypothesis.
- No claim of persistent Afterglow or cross-session memory without direct evidence.

## Phase 5 — Simplification and release decision

**Scope**
- Review each module for demonstrated value, overlap, maintenance cost, and failure modes.
- Remove or demote components that add complexity without measurable or observable benefit.
- Decide whether v0.9 remains a draft, becomes a candidate release, or should be restructured.

**Exit criteria**
- A short decision record explains keep / revise / remove for each major component.
- Release claims match the evidence actually collected.

## Active-file navigation

`C2E_ACTIVE_MAP_2026-12-14.md` identifies the active sources and supporting test documents. The package version remains `0.9-draft`; individual file versions remain independent.

## MUSE evaluation protocol

For each proposed change, MUSE should provide: (1) defect statement, (2) minimal reproduction, (3) root cause, (4) smallest safe patch, (5) regression fixtures including negative controls, (6) validation commands and actual outputs, (7) residual risks, and (8) explicit out-of-scope items. MUSE must distinguish a source inspection from an executed test and a synthetic test from live Host behavior.

## Current non-goals

- Do not begin CPG design or implementation before C2E completion.
- Do not turn optional axis fields into required fields.
- Do not add numeric personality scoring merely to make the model look measurable.
- Do not treat validator PASS as proof of natural, stable, or equivalent behavior across Hosts.


## Review-integration status — 2026-12-14

- Active Map added; it is an index, not a replacement for canonical source documents.
- D-2 clarified for the active Rollindex; the complete decision and scope limits are recorded separately.
- Eight minimal Live Host cases are prepared, with wording corrected and tool/permission conditions made explicit.
- No Live Host test execution is claimed by this revision.
