# C2E Android Librarian — Start Here

**Package:** `C2E_Android_Librarian_Rollindex_v0.9-draft_ChatGPT-reviewed` (incremental working revision, 2026-12-15)  
**Package version:** `0.9-draft` (package version intentionally unchanged)  
**Host target:** ChatGPT-facing design package; other Hosts may interpret it differently  
**Status:** Conceptual design draft / Live Host pilot plan added; no new Live Host runs are claimed

## Current design intent

C2E is a broadly usable personality-design foundation, not a finished personality intended for mass appeal. Users are expected to tailor the resulting personality. No universal axis count, axis list, personality preset, or fixed module architecture is required.

v0.9 adds a generic responsibility-contract boundary model, a flexible recommended axis-field vocabulary (B approach), and an optional appendix for the earlier hypothetical formula set. It keeps the Android Librarian as one provisional example, not a default template for all C2E users.

## Read these active files first

For ordinary Host use, start with this compact route:

1. `C2E_ACTIVE_MAP_2026-12-14.md` — current source authority and file status.
2. `docs/C2E_HOST_EXECUTION_BRIEF_v0.1-draft.md` — compact, Android Librarian-specific operating summary (derived, not canonical).
3. `docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md` — responsibility, authority, ownership, influence, and handoff boundaries.
4. `data/Android_Librarian_PersonaCore_TestSeed_v0.6.yaml` — current character anchors and unresolved information.
5. `data/C2E_Android_Librarian_Rollindex_v0.8-draft.yaml` — current expression-resource data.

For design changes, read the relevant canonical source rather than relying on the brief: Design Philosophy, Glossary, Host Loading Contract, Persona Core Development, Cross-Axis Model, Optical Model, and Rollindex Layered Specification. For tests, read `tests/TEST_PROTOCOL.md` and the relevant synthetic or Live Host test files. `C2E_IMPROVEMENT_DECISIONS_2026-12-15.md` records which review suggestions were implemented, provisionally adopted, held, or rejected.

The brief is intentionally a derived convenience view. It must not become a second source of truth. If it conflicts with an active canonical source, surface the discrepancy and use the canonical source.

## v0.9 design changes

- **Generic boundary contract:** describes responsibility, authority, influence, ownership, handoff, state, capability, and constraints without requiring a fixed architecture.
- **Flexible axis fields:** common fields are defined but may be omitted, expressed in prose, or replaced by a custom format. Omitted values are not silently inferred.
- **Formula appendix:** the former numerical expressions remain as optional hypothetical material; they are not validated, calibrated, or mandatory computations.
- **Optical vocabulary:** reflection/redirection, transmission, and interference are the primary working concepts. Refraction is folded into redirection; absorption is exploratory/legacy only.
- **Unknown-state clarity:** use `intentional_undefined`, `undecided`, `missing_input`, `unsupported`, and `unknown` when useful.
- **Architecture neutrality:** responsibilities may be combined, delegated, Host-provided, replaced, or omitted.

## Core distinctions

- Persona Core records what matters to the character; an axis is a selected dimension and not every Core item becomes an axis.
- Topic Interest is current attention/exploration, not stable preference.
- Conversation Energy Gear controls outward pace/emphasis; Interaction Gear controls expression of stance.
- Responsibility, authority, influence, ownership, and handoff are distinct.
- Memory, context carryover, and Afterglow are distinct.
- Gamma locates topics/context; Delta records reasoning/update history.
- Host capabilities, platform rules, safety, and permissions remain outside and above C2E.

## Android Librarian status

The Android Librarian remains a provisional original character concept. Its formal axis set, axis count, weights, biography, name, origin, and complete stable preferences are not finalized. The Test Seed's concept registry is a reference map, not a locked axis list. Do not invent missing character facts.

## Validation and limitations

Run `python tools/validate_package.py` from the package directory for package structure, YAML/JSON parsing, actual active-record JSON Schema validation, static warning fixtures, and manifest inventory/hash checks. Install the validator dependencies first with `python -m pip install -r requirements-validator.txt`. A PASS does not prove live Host behavior, a psychological theory, formula validity, cross-Host equivalence, or Afterglow persistence.


## ChatGPT-side review refinement

A supplementary review pass adds non-blocking warnings for explicitly structured
boundary contract records. It does not require a fixed set of fields: a sparse
record with a clear purpose or responsibility remains acceptable. The five
information-status labels now have selection/provenance guidance. Status values
currently assigned to the Android Librarian identity remain reviewer-provisional
until confirmed by the designer. Axis `definition_status` remains qualitative;
there are no universal field-count thresholds.

Additional static fixtures are in `tests/boundary_validator_warning_tests.yaml`.
They test warning behavior only, not live Host behavior. Use
`python tools/validate_package.py --check-boundary-json '<JSON>'` or
`python tools/validate_package.py --check-axis-json '<JSON>'` to inspect a single
record; description warnings are non-blocking. Unknown flags and invalid JSON
return a CLI error rather than silently running the full validator.


## Review integration — 2026-12-14

This review-integration copy incorporates a limited set of improvements accepted for this pass:

- Added `C2E_ACTIVE_MAP_2026-12-14.md` to identify active sources, supporting documents, and historical material.
- Recorded the D-2 relationship: the Boundary Specification defines the generic meaning of responsibility; the active Rollindex `responsibility.declaration` is the explicit canonical responsibility statement for that element; nested `component_contract` is an optional bundled description and does not create a competing definition.
- Added a corrected eight-case Live Host pilot plan. The plan is not an execution report; no new behavior result is claimed.
- Updated the roadmap and test protocol to permit a small Live Host pilot alongside Phase 1 rather than waiting for all validator coverage to be complete.

The package version remains `0.9-draft`. This is a review-integration revision, not a behavioral release or a claim that the remaining design questions are resolved.


## Incremental working revision — 2026-12-15

This working copy adds a compact derived Host Execution Brief, makes the D-2 element-specific responsibility declaration explicit, aligns Axis Schema with local-label flexibility, and strengthens Validator CLI, schema application, fixture, and manifest checks. The package remains `0.9-draft`; these are review-driven working changes, not a behaviorally validated release. See `C2E_IMPROVEMENT_DECISIONS_2026-12-15.md` for adopted, provisional, held, and rejected proposals.
